import json
import os
import re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\raymond\Desktop\DS-roadmap\roadmap")
EXPECTED_DIRS = [
    "1.1-Next.js",
    "1.2-React",
    "2.1-FastAPI",
    "2.2-JWT",
    "3.1-CrewAI",
    "3.2-LiteLLM",
    "3.3-Instructor",
    "4.1 - SQL Parsing and Optimization Tools",
    "4.2-Pandas",
    "5.1-ECharts",
    "5.2-Grafana",
    "6.1-AB-testing",
    "6.2-Causal-Inference",
    "6.3 - Database and Technology Selection",
]

BAD_PATTERNS = [r"\bTODO\b", r"\bTBD\b", r"待补充", r"此处省略", r"（略）"]


def get_dir_size_bytes(path: Path) -> int:
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            try:
                total += (Path(root) / f).stat().st_size
            except OSError:
                pass
    return total


def main():
    errors = []

    # 1. Check root required files
    for fname in ("INDEX.md", "manifest.json", "download_report.md"):
        p = BASE_DIR / fname
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"Missing or empty root file: {fname}")

    # 2. Check all 14 directories
    for dname in EXPECTED_DIRS:
        dpath = BASE_DIR / dname
        if not dpath.is_dir():
            errors.append(f"Missing directory: {dname}")
            continue

        for sub in ("EN", "ZH"):
            spath = dpath / sub
            if not spath.is_dir():
                errors.append(f"Missing {sub}/ in {dname}")
            elif not any(spath.iterdir()):
                errors.append(f"Empty {sub}/ in {dname}")

        readme = dpath / "README.md"
        if not readme.exists():
            errors.append(f"Missing README.md in {dname}")
        else:
            txt = readme.read_text(encoding="utf-8")
            if len(txt) < 800:
                errors.append(f"README.md too short ({len(txt)} chars) in {dname}")
            for sec in ("第一部分：英文完整学习线", "第二部分：中文独立学习线", "第三部分：进阶源码推荐与外部扩展链接"):
                if sec not in txt:
                    errors.append(f"README.md missing section '{sec}' in {dname}")
            for pat in BAD_PATTERNS:
                if re.search(pat, txt):
                    errors.append(f"README.md contains placeholder '{pat}' in {dname}")

    # 3. Check total disk usage <= 20 GB and individual repo <= 800 MB
    total_bytes = get_dir_size_bytes(BASE_DIR)
    total_gb = round(total_bytes / (1024 ** 3), 3)
    if total_gb > 20.0:
        errors.append(f"Total disk usage {total_gb} GB exceeds 20.0 GB limit!")

    for dname in EXPECTED_DIRS:
        for sub in ("EN", "ZH"):
            spath = BASE_DIR / dname / sub
            if spath.is_dir():
                for item in spath.iterdir():
                    sz_mb = round((get_dir_size_bytes(item) if item.is_dir() else item.stat().st_size) / (1024 ** 2), 2)
                    if sz_mb > 800:
                        errors.append(f"Oversized item ({sz_mb} MB > 800 MB): {dname}/{sub}/{item.name}")

    print("=== VERIFY_ALL AUDIT RESULT ===")
    print(f"Checked directories: {len(EXPECTED_DIRS)} / 14")
    print(f"Total disk usage: {total_gb} GB / 20.0 GB")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        raise SystemExit(1)
    else:
        print("ALL CHECKS PASSED (0 errors)!")


if __name__ == "__main__":
    main()
