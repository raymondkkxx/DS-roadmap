# 6.3 Database and Technology Selection — 数仓架构、OLAP 引擎对比与技术选型

> **在整体路线中的定位**：再聪明的 BI Agent，如果底层跑在设计混乱的慢查询库上也会体验崩塌。本模块帮助你建立清晰的数据存储选型决策树：什么时候用 **DuckDB**（嵌入式单机极速分析 Parquet/CSV）、什么时候用 **ClickHouse / Apache Doris**（百亿级高并发列式 OLAP 大宽表）、以及 **PostgreSQL/MySQL（OLTP 事务与权限元数据）** 与 **Redis（缓存/限流）** 的协作边界。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/ClickHouse_Official_Documentation_Index_llms.txt` | 官方文档索引 | ClickHouse 官方文档索引（MergeTree 引擎族、物化视图、分区与排序键设计）。 |
| `EN/DuckDB_AI_Context_Full_Docs_llms-full.txt` | DuckDB 完整上下文 | DuckDB 分析型 SQL 与 AI 工作流集成全量文档（Parquet 直查、零拷贝 Arrow 交互）。 |
| `EN/examples` | ClickHouse 官方案例 | `ClickHouse/examples` 仓库，包含真实数据集建模 DDL、高频分析 SQL 与集成示例。 |
| `EN/awesome-duckdb` | DuckDB 生态导航 | DuckDB 扩展插件（S3/Iceberg/JSON/Vector）、Python 集成与 BI 工具连接清单。 |
| `EN/data-engineering-zoomcamp` | 数据工程全景实战 | DataTalksClub 经典开源数仓课程，涵盖 Docker、PostgreSQL、DuckDB、dbt 分层建模（ODS->DWD->DWS->ADS）与流批处理。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`duckdb`、`clickhouse-connect`、Docker（可选）。
- **Step 1（预计 3 小时）：DuckDB 嵌入式 OLAP 极速实战**
  - 阅读 `EN/DuckDB_AI_Context_Full_Docs_llms-full.txt` 与 `EN/awesome-duckdb`。
  - 在 Python 中实践用 DuckDB 直接 SQL 查询本地 Parquet/CSV 并零拷贝转为 Pandas/Arrow（最适合轻量级 BI Agent 本地沙箱）。
- **Step 2（预计 4 小时）：ClickHouse 列式引擎与大宽表调优**
  - 浏览 `EN/examples` 与 `EN/ClickHouse_Official_Documentation_Index_llms.txt`，重点理解 `MergeTree` 的 `ORDER BY`（稀疏主键索引）与 `PARTITION BY` 设计原则——选错排序键会导致查询慢 100 倍。
- **Step 3（预计 4 小时）：现代数仓分层与 dbt 建模**
  - 重点阅读 `EN/data-engineering-zoomcamp/04-analytics-engineering/`（dbt 维度建模与指标层定义），理解为什么为 BI Agent 提供干净的 **ADS/DWS 大宽表** 比让 LLM 硬写 8 表 JOIN 更可靠。

### 3. 英文线阶段通关自检标准
- [ ] 能画出一张清晰的选型矩阵，对比 PostgreSQL/MySQL（OLTP）、DuckDB（单机嵌入式 OLAP）、ClickHouse/Doris（分布式实时 OLAP）与 Redis（KV 缓存）在延迟、并发、数据量级与 JOIN 能力上的边界。
- [ ] 能针对业务查询场景（如“按租户 + 日期范围查订单明细”）正确设计 ClickHouse `MergeTree` 的 `PARTITION BY` 与 `ORDER BY` 键。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/mysql-tutorial` | 中文数据库实战指南 | MySQL 核心原理、B+ 树索引优化、EXPLAIN 执行计划分析与分库分表基础中文教程（巩固 OLTP 与业务库调优基本功）。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：精读 `ZH/mysql-tutorial` 中的索引优化、事务隔离级别与慢查询 `EXPLAIN` 分析章节。

### 3. 中文线阶段通关自检标准
- [ ] 面对一条慢 SQL，能通过 `EXPLAIN` 判断是否发生全表扫描、索引失效（隐式类型转换/最左前缀破坏）或回表过多，并给出优化方案。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **ClickHouse 官方源码仓库**：[https://github.com/ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
  - **推荐切入模块**：`src/Storages/MergeTree/`（列式存储 Part 合并与稀疏索引实现）与 `src/Processors/`（向量化流水线执行引擎）。
- **DuckDB 官方源码仓库**：[https://github.com/duckdb/duckdb](https://github.com/duckdb/duckdb)
- **Apache Doris 官方源码仓库**：[https://github.com/apache/doris](https://github.com/apache/doris)

### 2. 外部文档与扩展链接
- ClickHouse 官方中文文档：[https://clickhouse.com/docs/zh/](https://clickhouse.com/docs/zh/)
- DuckDB 官方文档：[https://duckdb.org/docs/](https://duckdb.org/docs/)
- Apache Doris 官方文档：[https://doris.apache.org/zh-CN/docs/getting-started/what-is-apache-doris](https://doris.apache.org/zh-CN/docs/getting-started/what-is-apache-doris)
