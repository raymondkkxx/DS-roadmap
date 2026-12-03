# 3.1 CrewAI — 多 Agent 协同编排与自动化 BI 任务拆解

> **在整体路线中的定位**：单 Prompt 很难稳定完成复杂取数与归因分析。CrewAI 让你用**多 Agent 角色分工**构建 BI 流水线：例如“业务需求拆解 Agent” -> “Schema 检索与 SQL 生成 Agent” -> “SQL 校验执行与异常诊断 Agent” -> “高管结论撰写 Agent”，实现真正的端到端自动化分析。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/CrewAI_Official_Full_Documentation_llms-full.txt` | 官方全量文档 | CrewAI Agents、Tasks、Crews、Flows、Tools、Memory 与 `output_pydantic` 的完整官方文档，适合离线检索。 |
| `EN/crewAI-examples` | 官方实战案例库 | 官方维护的多 Agent 场景模板（含数据分析、研究报告生成、SQL/CSV 查询工具调用等完整项目）。 |
| `EN/crewAI` | 框架源码与内置工具 | CrewAI 框架源码，重点可查看 `src/crewai/` 下的 Flow 状态机与内置 Tool 接口定义。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10, < 3.13`、`crewai`、`crewai-tools`。
- **Step 1（预计 2.5 小时）：掌握 Agent / Task / Crew / Flow 核心抽象**
  - 检索 `EN/CrewAI_Official_Full_Documentation_llms-full.txt` 中的 `Core Concepts` 与 `Flows`（Flows 适合需要确定性条件分支的 BI 工作流，例如 SQL 执行报错后自动回环修复）。
- **Step 2（预计 4 小时）：拆解与运行官方案例**
  ```powershell
  cd "3.1-CrewAI\EN\crewAI-examples"
  # 选择具体子项目目录后按 pyproject.toml 安装依赖运行
  ```
  - 重点阅读包含自定义 `@tool` 和 `output_pydantic` 的示例，理解如何把 DuckDB/SQLGlot 封装为 Agent 工具。
- **Step 3（预计 3 小时）：搭建 3-Agent BI 原型**
  - 设计 `IntentAnalyst`（拆解指标口径）-> `SQLEngineer`（生成并执行只读 SQL）-> `InsightReporter`（结合 ECharts 配置与文字总结）。

### 3. 英文线阶段通关自检标准
- [ ] 能使用 `@tool` 装饰器为 CrewAI Agent 封装一个只读 SQL 执行工具，并在工具内部强制拦截 `DROP/DELETE/UPDATE`。
- [ ] 能利用 CrewAI `Flows` 实现“SQL 语法/执行报错 -> 自动将错误信息传回 SQL Agent 重试（最多 3 次）”的容错闭环。
- [ ] 能结合模块 `3.3-Instructor` 或 `output_pydantic` 让最终汇报 Agent 输出固定 JSON 结构供前端渲染。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/hello-agents` | 中文系统教程 | Datawhale 开源《从零开始构建智能体》中文教程，系统讲解 ReAct、Plan-and-Solve、多智能体协作与主流框架（含 CrewAI/LangGraph/AutoGen 对比）。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 4 小时）**：阅读 `ZH/hello-agents` 的多智能体协作章节，理解为什么“角色设定 + 清晰工具契约 + 结构化交接”能显著降低大模型幻觉率。

### 3. 中文线阶段通关自检标准
- [ ] 能向非技术业务方清晰讲明白 Multi-Agent 相比单轮 ChatGPT 对话在指标口径一致性、SQL 纠错率上的工程优势。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **CrewAI 官方仓库**：[https://github.com/crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)（已精简克隆至 `EN/crewAI`，推荐重点研读 `src/crewai/flow/flow.py` 与 `src/crewai/crew.py` 中的任务依赖与回调机制）。
- **CrewAI Tools 官方仓库**：[https://github.com/crewAIInc/crewAI-tools](https://github.com/crewAIInc/crewAI-tools)

### 2. 外部文档与扩展链接
- CrewAI 官方文档：[https://docs.crewai.com/](https://docs.crewai.com/)
