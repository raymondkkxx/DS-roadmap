# DS 转型与端到端自动化 BI Agent 实战学习路线总览（INDEX）

> **核心转型目标**：彻底摆脱低壁垒的“SQL 取数工具人”重复劳动，通过 **「AI 工程化落地（端到端自动化 BI Agent）」+「深层业务与因果实验科学（A/B 测试 + 因果推断 + 数仓架构）」** 构建双护城河。

---

## 一、 端到端自动化 BI Agent 系统串联架构

本路线图中的 14 个模块并非孤立知识点，而是直接对应生产级自动化 BI Agent 的六大核心子系统：

```text
[用户自然语言提问]
       │
       ▼
┌─────────────────────────────────────────────────────────────┐
│ 模块一：前端交互层 (1.1-Next.js / 1.2-React / 5.1-ECharts)   │
│ - SSE 流式对话气泡 + 动态 TanStack Table + ECharts 交互图表  │
└──────────────────────────────┬──────────────────────────────┘
                               │ HTTPS + JWT Bearer Token
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 模块二：后端服务与安全网关 (2.1-FastAPI / 2.2-JWT)           │
│ - 异步 API + SSE 推送 + RBAC 角色校验 + 行/列级数据权限隔离   │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 模块三：Agent 编排与模型网关 (3.1-CrewAI / 3.2-LiteLLM /     │
│         3.3-Instructor)                                      │
│ - CrewAI 多 Agent 拆解 -> LiteLLM 路由容灾 -> Instructor     │
│   Pydantic 强制输出严格 JSON (SQL + 图表 Option + 业务洞察)   │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 模块四：SQL 安全护栏与数据处理 (4.1-SQL Parsing / 4.2-Pandas)│
│ - sqlglot AST 拦截写操作 & 注入租户 WHERE -> DuckDB/CH 执行  │
│   -> Pandas 链式二次加工 -> 返回前端 ECharts / 表格           │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 模块五 & 六：可观测性、实验科学决策与底层数仓                 │
│ - 5.2-Grafana: 监控 Token 延迟/错误率 + 业务指标异动告警     │
│ - 6.1-AB-testing & 6.2-Causal-Inference: 科学归因与实验评估  │
│ - 6.3-Database Selection: DuckDB/ClickHouse/Doris/PG 选型   │
└─────────────────────────────────────────────────────────────┘
```

---

## 二、 全部 14 个模块目录索引与学习指南入口

| 模块 | 目录与指南链接 | 核心定位 | 英文线 (`EN/`) | 中文线 (`ZH/`) |
| :--- | :--- | :--- | :--- | :--- |
| **一、前端交互** | [1.1-Next.js](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/1.1-Next.js/README.md) | BI 门户、App Router 与 SSE 流式对话 UI | 官方 `llms-full.txt`、`next-shadcn-dashboard-starter`、`chatbot` | `nextjs-learn-cn`、`nextjs-tutorial` |
| **一、前端交互** | [1.2-React](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/1.2-React/README.md) | TanStack Table 动态表格与组件工程规范 | 官方 `llms.txt`、`TanStack/table`、`shadcn-admin`、`bulletproof-react` | `react` |
| **二、后端安全** | [2.1-FastAPI](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/2.1-FastAPI/README.md) | 异步 API、SSE 流式接口与数据连接脚手架 | `fastapi-best-practices`、`full-stack-fastapi-template`、`awesome-fastapi` | `fastapi_tutorial`、`FastAPI-project` |
| **二、后端安全** | [2.2-JWT](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/2.2-JWT/README.md) | JWT 认证、RBAC 角色与行/列级权限隔离 | `FastAPI-Authentication`、`fastapi-users`、`casbin-pycasbin` | `FastAPI-Template` |
| **三、Agent 引擎** | [3.1-CrewAI](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/3.1-CrewAI/README.md) | 多 Agent 分工协作与 Flows 容错编排 | 官方 `llms-full.txt`、`crewAI-examples`、`crewAI` | `hello-agents` |
| **三、Agent 引擎** | [3.2-LiteLLM](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/3.2-LiteLLM/README.md) | 多模型统一路由、Fallback 容灾与成本监控 | 官方 `llms-full.txt`、`anthropic-cookbook` | `one-api`（架构对照） |
| **三、Agent 引擎** | [3.3-Instructor](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/3.3-Instructor/README.md) | Pydantic 严格结构化输出与校验重试 | 官方 `llms.txt`、`instructor`、`pydantic-ai` | `llm-universe` |
| **四、SQL 与处理** | [4.1 - SQL Parsing and Optimization Tools](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/4.1%20-%20SQL%20Parsing%20and%20Optimization%20Tools/README.md) | `sqlglot` AST 安全拦截、血缘与 Text-to-SQL 评测 | `sqlglot`、`sqllineage`、`text2sql-eval-toolkit`、`sql-eval` | `Awesome-Text2SQL` |
| **四、SQL 与处理** | [4.2-Pandas](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/4.2-Pandas/README.md) | 链式清洗 Pipeline、向量化与内存优化 | `effective-pandas`、`pydata-book`、`pandas_exercises` | `joyful-pandas`、`Data-Science-Notes` |
| **五、可视化监控** | [5.1-ECharts](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/5.1-ECharts/README.md) | 动态业务图表模板与 React/Python 集成 | `echarts-for-react`、`echarts-examples`、`nightmend` | `pyecharts`、`Echarts-Demo` |
| **五、可视化监控** | [5.2-Grafana](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/5.2-Grafana/README.md) | AI 服务延迟/Token 监控与业务异动告警 | `dockprom`、`grafana-by-example-clickhouse`、`awesome-prometheus-alerts` | `prometheus-book` |
| **六、实验与架构** | [6.1-AB-testing](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/6.1-AB-testing/README.md) | 样本量、SRM 校验、CUPED 方差缩减与实验平台 | `abx-next`、`Blog-Posts`、`growthbook`、`experimentation-resources` | `exp-readings` |
| **六、实验与架构** | [6.2-Causal-Inference](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/6.2-Causal-Inference/README.md) | DID、PSM、合成控制与 DoWhy/EconML 实战 | Brady Neal PDF、`dowhy`、`EconML`、`mixtape` | `python-causality-handbook-zh`、`casual-inference` |
| **六、实验与架构** | [6.3 - Database and Technology Selection](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/6.3%20-%20Database%20and%20Technology%20Selection/README.md) | DuckDB/ClickHouse/Doris/PG 选型与数仓建模 | ClickHouse/DuckDB 文档、`examples`、`awesome-duckdb`、`data-engineering-zoomcamp` | `mysql-tutorial` |

---

## 三、 自动化 BI Agent 串联落地建议（4 阶段里程碑）

1. **MVP 阶段（第 1~2 周）：单机核心闭环**
   - 组合 `6.3(DuckDB)` + `4.1(sqlglot)` + `3.2(LiteLLM)` + `3.3(Instructor)` + `2.1(FastAPI)`，实现“自然语言 -> Pydantic 结构化 SQL -> `sqlglot` 只读校验 -> DuckDB 执行 -> 返回 JSON 与 ECharts Option”。
2. **多 Agent 与安全加固阶段（第 3~4 周）：企业级可用**
   - 引入 `3.1(CrewAI)` 拆分为“口径理解 + SQL 生成 + 洞察总结”三个角色；接入 `2.2(JWT + Casbin)`，在 `sqlglot` AST 中自动注入部门/租户行级过滤条件。
3. **交互前端与可观测性上线（第 5~6 周）：产品化交付**
   - 用 `1.1(Next.js)` + `1.2(TanStack Table)` + `5.1(ECharts)` 渲染流式对话与可下钻看板；接入 `5.2(Prometheus + Grafana)` 监控接口延迟、Token 成本与业务指标异动告警。
4. **深层 DS 业务壁垒融合（长期迭代）**：
   - 将 `6.1(A/B 测试 CUPED/SRM)` 与 `6.2(DoWhy/EconML 因果归因)` 封装为 BI Agent 的高级分析 Tool，让业务方不仅能“问出数据”，还能直接得到严谨的实验显著性与因果归因结论。

---

## 四、 工程清单文件
- 资源清单与预估审计：[manifest.json](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/manifest.json)
- 并发下载执行报告：[download_report.md](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/download_report.md)
- 下载调度脚本：[download_manager.py](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/download_manager.py)
- 自动验收脚本：[verify_all.py](file:///C:/Users/raymond/Desktop/DS-roadmap/roadmap/verify_all.py)
