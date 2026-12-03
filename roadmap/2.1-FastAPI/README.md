# 2.1 FastAPI — 高性能异步后端、SSE 流式接口与数据连接脚手架

> **在整体路线中的定位**：FastAPI 是串联前端交互与底层 AI Agent / 数据引擎的**核心业务中枢**。它负责接收自然语言问题、调用 CrewAI/LiteLLM/Instructor 完成推理、安全执行 SQL 并通过 **SSE（Server-Sent Events）** 将思考过程与最终图表/数据流式推送到前端。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/fastapi-best-practices` | 最佳实践指南 | 极具实战价值的 FastAPI 生产规范，涵盖项目目录划分、异步 I/O 陷阱（避免阻塞事件循环）、Pydantic 校验与依赖注入。 |
| `EN/full-stack-fastapi-template` | 官方全栈脚手架 | FastAPI 作者维护的官方全栈模板，包含 SQLModel/PostgreSQL 集成、Docker Compose 编排、Pytest 异步测试与 Alembic 数据库迁移。 |
| `EN/awesome-fastapi` | 生态导航库 | 精选 FastAPI 生态工具清单，可按需检索异步数据库驱动（`asyncpg`）、SSE 插件（`sse-starlette`）与监控中间件。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`uv` 或 `pip`、Docker（可选，用于启动 PostgreSQL）。
- **Step 1（预计 2.5 小时）：避坑与工程规范**
  - 通读 `EN/fastapi-best-practices/README.md`，重点关注 `Async`（千万不要在 `async def` 路由中直接跑阻塞的同步 Pandas 大计算或同步 DB 查询，需用 `run_in_threadpool` 或异步驱动）和 `Dependencies` 章节。
- **Step 2（预计 4 小时）：拆解官方全栈脚手架**
  ```powershell
  cd "2.1-FastAPI\EN\full-stack-fastapi-template\backend"
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  pip install -e .
  ```
  - 重点阅读 `backend/app/api/`、`backend/app/core/db.py` 与 `backend/app/models.py`。
- **Step 3（预计 2 小时）：构建 BI Agent SSE 流式接口**
  - 参考 `EN/awesome-fastapi` 中的 SSE 方案，编写一个返回 `StreamingResponse(..., media_type="text/event-stream")` 的异步生成器端点，分阶段推送 `status`（正在解析意图）、`sql`（生成的查询）、`data`（表格 JSON）和 `chart`（ECharts Option）。

### 3. 英文线阶段通关自检标准
- [ ] 能用自己的话解释 `async def` 与普通 `def` 路由在 FastAPI 中的线程池调度差异，并正确处理 Pandas/DuckDB 同步调用。
- [ ] 能在 `full-stack-fastapi-template` 中新增一个 `/api/v1/bi/ask` 流式接口，支持前端 `EventSource` 或 `fetch` 逐块接收 JSON 事件。
- [ ] 能使用 `Pytest` + `httpx.AsyncClient` 为异步接口编写自动化测试。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/fastapi_tutorial` | 图书配套源码 | 《FastAPI Web开发入门、进阶与实战》官方源码仓库，涵盖路由、WebSocket、数据库异步操作与部署实战。 |
| `ZH/FastAPI-project` | 中文实战合集 | 多个开箱即用的 FastAPI 中文实战 Demo 与后台管理模板，适合快速对照学习。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：按章节浏览 `ZH/fastapi_tutorial` 源码，重点运行基础路由、请求体验证与 WebSocket/实时通信示例。
- **Step 2（预计 2 小时）**：参考 `ZH/FastAPI-project` 中的后台项目结构，对比中英文脚手架的异同，确定个人 BI 后端代码骨架。

### 3. 中文线阶段通关自检标准
- [ ] 能独立搭建包含配置管理（`pydantic-settings`）、结构化日志、全局异常捕获和 CORS 跨域配置的生产级 FastAPI 服务。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **FastAPI 官方源码仓库**：[https://github.com/fastapi/fastapi](https://github.com/fastapi/fastapi)
  - **推荐切入模块**：
    - `fastapi/routing.py` & `fastapi/dependencies/utils.py`：理解 FastAPI 如何基于 Starlette 实现类型注解自动解析与多层依赖注入（DI）。
- **Starlette（FastAPI 底层 ASGI 框架）**：[https://github.com/encode/starlette](https://github.com/encode/starlette)

### 2. 外部文档与扩展链接
- FastAPI 官方中文文档：[https://fastapi.tiangolo.com/zh/](https://fastapi.tiangolo.com/zh/)
- FastAPI SSE 原生支持指南：[https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)
