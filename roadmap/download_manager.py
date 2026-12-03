import json
import os
import subprocess
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path(r"C:\Users\raymond\Desktop\DS-roadmap\roadmap")
MANIFEST_PATH = BASE_DIR / "manifest.json"
REPORT_PATH = BASE_DIR / "download_report.md"
MAX_TOTAL_BYTES = 19 * 1024 * 1024 * 1024  # 19 GB safety cap (< 20 GB limit)

# Inject proxy if not already set
if not os.environ.get("HTTP_PROXY"):
    os.environ["HTTP_PROXY"] = "http://127.0.0.1:7890"
if not os.environ.get("HTTPS_PROXY"):
    os.environ["HTTPS_PROXY"] = "http://127.0.0.1:7890"

size_lock = threading.Lock()
running_total_bytes = 0



def get_dir_size_bytes(path: Path) -> int:
    total = 0
    if not path.exists():
        return 0
    for root, _, files in os.walk(path):
        for f in files:
            fp = Path(root) / f
            try:
                total += fp.stat().st_size
            except OSError:
                pass
    return total


def safe_filename(name: str, url: str) -> str:
    tail = url.rstrip("/").split("/")[-1]
    if "." in tail and len(tail) < 80:
        # Prefix with sanitized title if generic like llms-full.txt
        prefix = "".join(c if c.isalnum() or c in "-_" else "_" for c in name.split("(")[0].strip())[:40].strip("_")
        if tail in ("llms-full.txt", "llms.txt"):
            return f"{prefix}_{tail}"
        return tail
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in name)[:60]


def download_item(item: dict) -> dict:
    folder = item["folder"]
    lang = item["lang"]
    rtype = item["type"]
    title = item["title"]
    url = item["url"]

    target_parent = BASE_DIR / folder / lang
    target_parent.mkdir(parents=True, exist_ok=True)

    if rtype == "external_link":
        return {**item, "status": "EXTERNAL_LINK", "actual_mb": 0.0, "local_path": "", "error": ""}

    # Check global budget before starting
    with size_lock:
        if running_total_bytes >= MAX_TOTAL_BYTES:
            return {**item, "status": "SKIPPED_BUDGET", "actual_mb": 0.0, "local_path": "", "error": "20GB budget cap reached"}

    if rtype == "git_repo":
        repo_name = url.rstrip("/").split("/")[-1]
        dest = target_parent / repo_name
        if dest.exists() and any(dest.iterdir()):
            sz = round(get_dir_size_bytes(dest) / (1024 * 1024), 2)
            return {**item, "status": "SKIPPED_EXISTS", "actual_mb": sz, "local_path": str(dest), "error": ""}
        try:
            cmd = ["git", "clone", "--depth", "1", url, str(dest)]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=300, env=os.environ.copy())
            if res.returncode == 0 and dest.exists():
                sz = round(get_dir_size_bytes(dest) / (1024 * 1024), 2)
                return {**item, "status": "SUCCESS", "actual_mb": sz, "local_path": str(dest), "error": ""}
            else:
                err = (res.stderr or res.stdout or "git clone failed").strip()[-300:]
                return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": err}
        except Exception as e:
            return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": str(e)}

    elif rtype == "direct_file":
        fname = safe_filename(title, url)
        dest = target_parent / fname
        if dest.exists() and dest.stat().st_size >= 1024:
            sz = round(dest.stat().st_size / (1024 * 1024), 2)
            return {**item, "status": "SKIPPED_EXISTS", "actual_mb": sz, "local_path": str(dest), "error": ""}
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                ct = resp.headers.get("Content-Type", "").lower()
                if "text/html" in ct:
                    return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": f"Rejected HTML response ({ct})"}
                chunks = []
                first_chunk = resp.read(512)
                if first_chunk.lstrip().lower().startswith((b"<!doctype html", b"<html")):
                    return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": "Rejected HTML body"}
                chunks.append(first_chunk)
                while True:
                    buf = resp.read(65536)
                    if not buf:
                        break
                    chunks.append(buf)
                data = b"".join(chunks)
            if len(data) < 1024:
                return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": f"File too small ({len(data)} bytes)"}
            dest.write_bytes(data)
            sz = round(len(data) / (1024 * 1024), 2)
            return {**item, "status": "SUCCESS", "actual_mb": sz, "local_path": str(dest), "error": ""}
        except Exception as e:
            return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": str(e)}

    return {**item, "status": "FAILED", "actual_mb": 0.0, "local_path": "", "error": f"Unknown type {rtype}"}


def main():
    global running_total_bytes
    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Missing {MANIFEST_PATH}")

    running_total_bytes = get_dir_size_bytes(BASE_DIR)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    # Ensure EN/ and ZH/ exist for all 14 folders
    for d in BASE_DIR.iterdir():
        if d.is_dir():
            (d / "EN").mkdir(exist_ok=True)
            (d / "ZH").mkdir(exist_ok=True)

    results = []
    start = time.time()
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(download_item, item): item for item in manifest}
        for fut in as_completed(futures):
            res = fut.result()
            results.append(res)
            print(f"[{res['status']}] {res['folder']} ({res['lang']}) - {res['title']} ({res['actual_mb']} MB)")

    elapsed = round(time.time() - start, 1)
    total_mb = round(get_dir_size_bytes(BASE_DIR) / (1024 * 1024), 2)
    total_gb = round(total_mb / 1024, 3)

    ok_cnt = sum(1 for r in results if r["status"] in ("SUCCESS", "SKIPPED_EXISTS"))
    fail_cnt = sum(1 for r in results if r["status"] == "FAILED")
    ext_cnt = sum(1 for r in results if r["status"] == "EXTERNAL_LINK")

    lines = [
        "# DS-Roadmap Download Report\n",
        f"- **Elapsed Time**: {elapsed}s",
        f"- **Total Disk Usage**: {total_mb} MB ({total_gb} GB / 20.0 GB limit)",
        f"- **Downloaded / Present**: {ok_cnt}",
        f"- **Failed**: {fail_cnt}",
        f"- **External Links Recorded**: {ext_cnt}\n",
        "## Detailed Results\n",
        "| Folder | Lang | Type | Title | Status | Size (MB) | Error |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in sorted(results, key=lambda x: (x["folder"], x["lang"], x["title"])):
        err_clean = r["error"].replace("|", "/").replace("\n", " ")[:120]
        lines.append(f"| {r['folder']} | {r['lang']} | {r['type']} | {r['title']} | {r['status']} | {r['actual_mb']} | {err_clean} |")

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nReport written to {REPORT_PATH}")
    print(f"Summary: OK={ok_cnt}, FAIL={fail_cnt}, EXT={ext_cnt}, Total={total_gb} GB")


if __name__ == "__main__":
    main()
