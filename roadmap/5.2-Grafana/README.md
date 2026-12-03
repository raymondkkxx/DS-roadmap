# 5.2 Grafana — AI Agent 可观测性与业务指标异动告警平台

> **在整体路线中的定位**：系统上线后，你需要同时盯住两条生命线：**一是 AI Agent 工程健康度**（FastAPI 接口 P95 延迟、LiteLLM Token 消耗速率、错误率、CPU/GPU 资源），**二是业务核心指标异动**（GMV 突降、转化率异常波动）。Grafana + Prometheus 让你用统一的可视化告警体系接管“人肉盯盘”。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/dockprom` | Docker 监控全栈 | 一键启动 Prometheus + Grafana + cAdvisor + Node Exporter + Alertmanager 的 Docker Compose 实战栈，含现成看板 JSON。 |
| `EN/grafana-by-example-clickhouse` | Grafana+OLAP 示例 | Grafana 官方维护的 ClickHouse + Docker Compose 示例，演示如何直接把 OLAP 业务库接入 Grafana 做业务指标看板与告警。 |
| `EN/awesome-prometheus-alerts` | 告警规则大全 | 生产级 Prometheus PromQL 告警规则库（涵盖服务宕机、高延迟、磁盘/内存异常、数据库连接池耗尽等）。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Docker Desktop / Docker Compose。
- **Step 1（预计 2.5 小时）：本地拉起 Prometheus + Grafana 全栈**
  ```powershell
  cd "5.2-Grafana\EN\dockprom"
  # 参考 README 启动容器栈，访问 Grafana (默认端口 3000)
  ```
- **Step 2（预计 3 小时）：配置业务库数据源与告警规则**
  - 阅读 `EN/grafana-by-example-clickhouse` 与 `EN/awesome-prometheus-alerts/dist/rules/`，学习如何编写带同比/环比偏移（`offset 7d`）的 PromQL 异动检测规则，以及如何将企业微信/钉钉/Slack Webhook 接入 Alertmanager。
- **Step 3（预计 2 小时）：暴露 FastAPI + LiteLLM 指标**
  - 结合 `prometheus-fastapi-instrumentator` 为 FastAPI 暴露 `/metrics`，在 Grafana 中绘制 LLM Token 吞吐、首字延迟（TTFT）与 SQL 执行失败率面板。

### 3. 英文线阶段通关自检标准
- [ ] 能通过 Docker Compose 在本地成功运行 Grafana + Prometheus，并导入或自定义一个包含 QPS、P95 延迟、5xx 错误率与 Token 消耗的监控看板。
- [ ] 能写出一条基于 `offset` 或标准差（`avg_over_time` / `stddev_over_time`）的 PromQL 告警规则，用于捕获业务指标突降。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/prometheus-book` | 中文开源经典书 | 《Prometheus 操作指南》（`yunlzheng/prometheus-book`），系统讲解时序数据模型、PromQL 语法、Exporter 开发、Alertmanager 告警路由与 Grafana 集成。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 4 小时）**：重点精读 `ZH/prometheus-book` 中的 `PromQL`、`Alertmanager` 与 `Grafana` 相关章节，彻底搞懂 Counter/Gauge/Histogram 三种核心指标类型在代码埋点时的选型差异。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰区分 `rate()` 与 `irate()` 的适用场景，并正确使用 `histogram_quantile(0.95, ...)` 计算 BI Agent 接口的 P95 响应时间。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **Grafana 官方源码仓库**：[https://github.com/grafana/grafana](https://github.com/grafana/grafana)
  - **推荐切入模块**：`pkg/services/ngalert/`（统一告警引擎实现）与 `pkg/tsdb/`（各类数据源查询适配器）。
- **Prometheus 官方源码仓库**：[https://github.com/prometheus/prometheus](https://github.com/prometheus/prometheus)

### 2. 外部文档与扩展链接
- Grafana 官方仪表盘模板市场：[https://grafana.com/grafana/dashboards/](https://grafana.com/grafana/dashboards/)
- Prometheus 官方文档：[https://prometheus.io/docs/introduction/overview/](https://prometheus.io/docs/introduction/overview/)
