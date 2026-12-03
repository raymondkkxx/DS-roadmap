# 4.1 SQL Parsing and Optimization Tools — SQL 语法树解析、血缘追踪与 Text-to-SQL 评估

> **在整体路线中的定位**：这是 BI Agent **最核心的技术护城河**之一。LLM 生成的 SQL 绝不能直接丢给生产数据库执行！通过 `sqlglot` 解析 AST（抽象语法树），你可以实现：**只读安全拦截（禁写删表）、行级权限 `WHERE` 条件自动注入、跨数据库方言转换（MySQL <-> ClickHouse <-> DuckDB）、以及结合 `sqllineage` 自动生成数据血缘与语义等价性评估**。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/sqlglot` | 核心 AST 解析库 | 纯 Python 编写的 SQL 解析器、转译器（支持 20+ 方言）与优化器，Text-to-SQL 工程必备基础设施。 |
| `EN/sqllineage` | 数据血缘分析工具 | 基于 Python 的表级与列级 SQL 血缘分析引擎，可自动梳理复杂数仓脚本的表依赖与字段加工链路。 |
| `EN/text2sql-eval-toolkit` | Text-to-SQL 评估集 | IBM 开源的 Text-to-SQL 评估框架，内置基于 `sqlglot` 的语义等价性校验（`sqlglot_equivalence`）与执行准确率评测。 |
| `EN/sql-eval` | 基准评测框架 | Defog 开源的轻量级 Text-to-SQL 评测工具，提供标准化评测数据集与 SQL 比对脚本。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`sqlglot`、`sqllineage`。
- **Step 1（预计 3.5 小时）：吃透 `sqlglot` AST 操作**
  - 阅读 `EN/sqlglot/README.md` 与 `EN/sqlglot/posts/`（官方深度解析博客，含 Optimizer 原理）。
  - 动手练习 4 个高频 BI Agent 场景：
    1. **方言转译**：`sqlglot.transpile(sql, read="mysql", write="clickhouse")`
    2. **安全护栏**：遍历 AST 检查是否仅包含 `exp.Select`（拒绝 `Drop`/`Delete`/`Insert`/`Update`）。
    3. **权限注入**：使用 `.where("dept_id = 'sales'")` 在 AST 层安全注入租户/部门隔离条件。
    4. **表/列提取**：`parsed.find_all(exp.Table)` 提取涉及的物理表，核对用户是否有权访问。
- **Step 2（预计 2 小时）：用 `sqllineage` 梳理数仓血缘**
  ```powershell
  pip install sqllineage
  sqllineage -e "INSERT INTO ads_sales SELECT a.dt, b.city FROM dwd_order a JOIN dim_user b ON a.uid=b.id" -l column
  ```
- **Step 3（预计 2.5 小时）：Text-to-SQL 自动化评测**
  - 阅读 `EN/text2sql-eval-toolkit` 与 `EN/sql-eval`，理解为什么不能只用字符串精确匹配（Exact Match）评估 LLM 生成的 SQL，而必须结合 Execution Accuracy 与 AST 语义等价性。

### 3. 英文线阶段通关自检标准
- [ ] 能编写一个 Python 函数 `guard_and_rewrite_sql(sql, allowed_tables, tenant_id, dialect)`：校验 SQL 语法、拦截非 SELECT 语句、验证表白名单、自动注入 `tenant_id` 过滤条件并转译为目标方言。
- [ ] 能使用 `sqllineage` 分析一条多 CTE 的复杂 SQL，输出表级与列级血缘关系图。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/Awesome-Text2SQL` | 中文综述与资源库 | 收录 Text-to-SQL 经典论文、中文数据集（如 DuSQL、CSpider）、Schema Linking 技巧与工程落地实战项目索引。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 2.5 小时）**：通读 `ZH/Awesome-Text2SQL/README.md`，梳理 Text-to-SQL 从传统微调到 LLM + RAG（Schema Linking / Few-Shot SQL 检索）的技术演进路线，标记中文多表关联与口径歧义的典型解法。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰阐述企业级 Text-to-SQL 准确率从 60% 提升到 90%+ 的工程抓手（精简 Schema 注入、业务同义词/口径词典、AST 校验纠错闭环、黄金 SQL 评测集回归）。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **SQLGlot 核心优化器**：`EN/sqlglot/sqlglot/optimizer/`（重点阅读 `qualify_columns.py`、`annotate_types.py`、`pushdown_predicates.py`，理解 SQL 逻辑计划优化的底层实现）。
- **Apache Calcite（工业级 SQL 解析与 CBO 优化器标准）**：[https://github.com/apache/calcite](https://github.com/apache/calcite)

### 2. 外部文档与扩展链接
- SQLGlot 官方文档：[https://sqlglot.com/](https://sqlglot.com/)
- SQLLineage 官方文档：[https://sqllineage.readthedocs.io/](https://sqllineage.readthedocs.io/)
