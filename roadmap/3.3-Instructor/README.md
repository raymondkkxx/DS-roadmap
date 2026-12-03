# 3.3 Instructor — 基于 Pydantic 的 LLM 严格结构化输出引擎

> **在整体路线中的定位**：自动化 BI Agent 最怕大模型“口若悬河却无法被下游代码解析”。Instructor 通过 **Pydantic Schema + 自动校验重试（Validation Retry）**，强制 LLM 稳定输出严格符合类型的 JSON 对象——无论是“可执行的 SQL + 参数说明”、“ECharts 图表配置”还是“归因分析结论卡片”，都能直接反序列化为 Python 对象交给前端渲染。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/Instructor_Official_Documentation_Index_llms.txt` | 官方文档索引 | Instructor 官方文档结构索引，快速定位 Validation、Streaming、LiteLLM 集成与 Partial Streaming 章节。 |
| `EN/instructor` | 核心库源码与示例 | `567-labs/instructor` 完整仓库，含 `examples/` 目录（SQL 生成、数据提取、流式局部对象 `Partial[Model]`、Tenacity 自动重试）。 |
| `EN/pydantic-ai` | 进阶 Agent 框架 | Pydantic 官方出品的类型安全 Agent 框架，适合将 Instructor 的结构化输出能力进一步扩展到依赖注入与工具调用。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`instructor`、`pydantic>=2.0`、`litellm`。
- **Step 1（预计 2 小时）：理解 Schema 约束与 Validator 自动纠错**
  - 阅读 `EN/instructor/docs/concepts/` 中的 `validation.md` 与 `retrying.md`。
  - 重点掌握如何用 `@field_validator` / `@model_validator` 校验 LLM 生成的字段（例如：在 Validator 中直接调用 `sqlglot.parse_one(v)` 校验 SQL 语法，若报错则把异常栈喂回给 LLM 自动修正！）。
- **Step 2（预计 3 小时）：结合 LiteLLM 与流式局部渲染**
  - 运行 `EN/instructor/examples/` 中的 `litellm` 与 `partial_streaming` 示例：
  ```powershell
  cd "3.3-Instructor\EN\instructor"
  # 参考 examples/ 目录编写测试脚本：
  # client = instructor.from_provider("litellm/openai/gpt-4o-mini")
  ```
- **Step 3（预计 2 小时）：对比 PydanticAI**
  - 浏览 `EN/pydantic-ai/examples/`，了解如何在复杂多步工具调用中保持端到端的类型安全。

### 3. 英文线阶段通关自检标准
- [ ] 能定义一个包含 `sql: str`、`chart_type: Literal["bar", "line", "pie", "funnel"]`、`x_field: str`、`y_fields: list[str]`、`insight: str` 的 `BIResponse` Pydantic 模型，并用 Instructor 稳定提取。
- [ ] 能编写自定义 `@field_validator` 联动 `sqlglot` 校验生成 SQL 的合法性，验证当故意触发校验失败时 `max_retries=3` 能驱动 LLM 自我修复。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/llm-universe` | 中文 LLM 实战教程 | Datawhale《面向开发者的 LLM 入门》中文项目，涵盖 API 调用、Prompt 工程、结构化 JSON 提取与 RAG 系统搭建。 |

> **说明**：`Instructor` 属于较新的细分工程库，国内暂无高星独立中文镜像，此处配置中文 LLM 工程实战仓库 `llm-universe` 夯实中文 Prompt 约束与应用开发基础，英文前沿用法请结合第一部分 `EN/instructor` 实操。

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：阅读 `ZH/llm-universe` 中的 Prompt 工程与结构化输出章节，理解如何通过 Few-Shot 与清晰字段描述提升中文业务术语（如 GMV、复购率、留存率）的提取准确率。

### 3. 中文线阶段通关自检标准
- [ ] 能总结出中文业务场景下提高 LLM 结构化输出稳定性的 3 个关键技巧（字段 `Field(description=...)` 精确定义、枚举 `Literal` 约束、Validator 确定性兜底）。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **Instructor 官方源码**：`EN/instructor/instructor/`（已完整落盘，重点阅读 `patch.py` 与 `retry.py`，理解其如何拦截 OpenAI/LiteLLM 响应并注入 Pydantic 校验循环）。
- **Pydantic V2 核心（Rust 校验引擎）**：[https://github.com/pydantic/pydantic](https://github.com/pydantic/pydantic)

### 2. 外部文档与扩展链接
- Instructor 官方文档：[https://python.useinstructor.com/](https://python.useinstructor.com/)
- PydanticAI 官方文档：[https://ai.pydantic.dev/](https://ai.pydantic.dev/)
