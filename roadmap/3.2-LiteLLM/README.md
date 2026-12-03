# 3.2 LiteLLM — 多模型统一路由网关、Fallback 容灾与成本监控

> **在整体路线中的定位**：生产环境下的 BI Agent 不能绑定单一模型供应商。LiteLLM 让你用**同一套 OpenAI 兼容接口**无缝调度 GPT-4o、Claude 3.5/3.7、Gemini 2.5 与本地 Ollama/vLLM 模型，并支持按“意图识别用轻量快模型、复杂 SQL 生成用强推理模型”做分级路由，以及自动 Fallback 容灾与 Token 成本统计。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/LiteLLM_Official_Full_Documentation_llms-full.txt` | 官方全量文档 | LiteLLM Python SDK 与 Proxy Server 的完整文档（含 `Router` 负载均衡、Fallback、Redis 缓存与 Prometheus 成本指标导出）。 |
| `EN/anthropic-cookbook` | 多模型实战食谱 | Anthropic 官方 Cookbook，涵盖 Prompt 路由、Tool Use 最佳实践、评估基准与结构化输出模式，可配合 LiteLLM 统一调用验证。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`litellm`、`litellm[proxy]`。
- **Step 1（预计 2 小时）：LiteLLM SDK 与 Router 路由策略**
  - 检索 `EN/LiteLLM_Official_Full_Documentation_llms-full.txt` 中的 `Router`、`Fallbacks`、`Caching`、`Spend Tracking` 章节。
  - 掌握 `litellm.completion(model="gemini/gemini-2.5-flash", ...)` 与 `Router(model_list=[...], fallbacks=[...])` 的配置语法。
- **Step 2（预计 3 小时）：部署 LiteLLM Proxy + 成本监控**
  ```powershell
  pip install "litellm[proxy]"
  # 编写 config.yaml 配置多模型别名与 fallback 后启动网关：
  litellm --config config.yaml --port 4000
  ```
  - 验证当主模型触发 `RateLimitError`（429）或超时时，网关自动无缝切换至备用模型。
- **Step 3（预计 2 小时）：对接 BI Agent 成本核算**
  - 学习如何通过 `litellm.completion_cost()` 或 Proxy `/metrics` 端点统计每次自然语言取数消耗的 Token 与美元成本，为后续 `5.2-Grafana` 监控提供数据源。

### 3. 英文线阶段通关自检标准
- [ ] 能编写一份 `litellm_config.yaml`，将逻辑模型名 `bi-sql-heavy` 映射到主模型 + 备选模型，并配置超时重试与 Fallback。
- [ ] 能在 Python 代码中通过 `litellm` 统一调用至少 2 家不同厂商的模型（或云端 + 本地 Ollama），并准确记录单次请求的延迟与 `response_cost`。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/one-api` | 中文网关源码 | 国内开源生态最成熟的 LLM 接口管理与分发系统（Go + React），中文文档极其完善，涵盖多渠道聚合、额度计费、令牌管理与失败重试机制。 |

> **说明**：`LiteLLM` 作为前沿英文开源网关，国内高质量独立中文源码较少，此处精选架构高度对等的中文原生网关 `one-api` 作为中文线对照学习资源，不以英文资料充数。

### 2. 中文线学习与实操顺序
- **Step 1（预计 2.5 小时）**：阅读 `ZH/one-api/README.md` 与渠道分发逻辑，对比 `One-API`（偏重多渠道 Key 池、用户额度与界面管理）与 `LiteLLM`（偏重 Python SDK 深度集成、CrewAI/Instructor 原生适配与可观测性）的适用边界。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰阐述企业内部搭建统一 LLM 网关在 API Key 集中管控、部门成本分摊、限流熔断和模型热切换上的核心价值。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **LiteLLM 官方源码仓库**：[https://github.com/BerriAI/litellm](https://github.com/BerriAI/litellm)（注：因该仓库含大量测试与历史资产，体积约 3.3GB，已按约束跳过本地克隆，请在线按需精读）
  - **推荐切入模块**：
    - `litellm/router.py`：理解多部署负载均衡（Least-busy / Latency-based）与异常冷却（Cooldown）算法。
    - `litellm/proxy/proxy_server.py`：理解网关鉴权、虚拟 Key 预算控制与 Prometheus 指标暴露。

### 2. 外部文档与扩展链接
- LiteLLM 官方文档：[https://docs.litellm.ai/](https://docs.litellm.ai/)
