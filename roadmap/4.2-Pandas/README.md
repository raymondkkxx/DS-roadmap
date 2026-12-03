# 4.2 Pandas — 自动化数据清洗 Pipeline、向量化性能与内存优化

> **在整体路线中的定位**：SQL 取数之后，往往还需要二次特征加工、缺失值处理、同比/环比计算与透视表重塑。本模块让你告别低效 `iterrows()` 循环，掌握 **Method Chaining（链式流水线）、向量化提速、Category/Downcast 内存压缩**，为 FastAPI 后端与数据分析 Agent 提供高吞吐数据处理引擎。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/effective-pandas` | 高性能与地道写法 | Pandas 核心开发者 Tom Augspurger 的《Effective Pandas》系列，深度讲解 Method Chaining、索引对齐、Tidy Data 与性能优化。 |
| `EN/pydata-book` | 经典教材源码 | Pandas 作者 Wes McKinney《Python for Data Analysis》第 3 版官方全部 Jupyter Notebooks 与真实数据集。 |
| `EN/pandas_exercises` | 实战刷题库 | 涵盖 Filtering、Grouping、Apply、Merge、Time Series、Stats 的分主题练习题与标准答案，适合快速强化肌肉记忆。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`pandas`、`numpy`、`pyarrow`、`jupyter`。
- **Step 1（预计 3 小时）：建立地道 Pandas 流水线思维**
  - 阅读 `EN/effective-pandas` 中的 Notebooks，重点学习 `.pipe()`、`.assign()`、`.query()` 链式调用（非常便于封装成可复用的自动化清洗 Pipeline）。
- **Step 2（预计 4 小时）：内存压缩与向量化提速**
  - 结合 `EN/pydata-book` 的第 7、10、11、12 章（数据清洗、分组聚合、时间序列、Arrow 后端），实践以下优化技巧：
    - 字符串低基数列转 `category`；数值列 `pd.to_numeric(..., downcast="float")`；
    - 用 `np.where` / `np.select` / `.str` 向量化替代 `df.apply(axis=1)`。
- **Step 3（预计 3 小时）：高频操作专项训练**
  - 挑做 `EN/pandas_exercises` 中 `04_Apply`、`05_Merge`、`07_Visualization` 与 `09_Time_Series` 的题目。

### 3. 英文线阶段通关自检标准
- [ ] 能将一段包含多步清洗、关联、同比计算的杂乱脚本重构为清晰的 `.pipe().assign().groupby().agg()` 链式函数。
- [ ] 面对一个 100 万行 CSV/Parquet 数据集，能通过指定 `dtype_backend="pyarrow"` 与列裁剪将内存占用降低 50%+ 且处理耗时控制在秒级。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/joyful-pandas` | 中文系统教程 | Datawhale 出品的高口碑 Pandas 中文开源教程与综合习题，结构清晰、贴合国内互联网业务场景（含变形、透视、窗口函数等）。 |
| `ZH/Data-Science-Notes` | 数据科学笔记合集 | 涵盖 Python 基础、NumPy、Pandas、数据可视化与特征工程的中文长期维护笔记仓库。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 4 小时）**：按顺序阅读 `ZH/joyful-pandas` 核心章节（索引、分组、变形 `pivot`/`melt`、连接、缺失值、时序），并在本地 Jupyter 中运行随章综合练习。
- **Step 2（预计 2 小时）**：查阅 `ZH/Data-Science-Notes` 中的 Pandas 与特征工程速查部分，整理自己的常用代码片段库（Snippets）。

### 3. 中文线阶段通关自检标准
- [ ] 能不查文档独立写出多层索引（MultiIndex）聚合、窗口滚动计算（`rolling`）、以及 `merge` 后的多对多膨胀校验逻辑。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **Pandas 官方源码仓库**：[https://github.com/pandas-dev/pandas](https://github.com/pandas-dev/pandas)
  - **推荐切入模块**：
    - `pandas/core/groupby/`：理解分组聚合的 Cython/Arrow 加速路径。
    - `pandas/core/internals/`（BlockManager / ArrayManager）：理解列式内存布局与 Copy-on-Write (CoW) 机制。

### 2. 外部电子书与网盘扩展链接
- **《利用 Python 进行数据分析》等电子书导航仓库**：[https://github.com/forthespada/CS-Books](https://github.com/forthespada/CS-Books)
  - 仓库内收录的百度网盘分享提取码记录（来自开源仓库公开索引，若链接失效可至原仓库 Issue 区核对最新镜像）：
    - 《利用Python进行数据分析》提取码：`o5jb` / `2hdl`
    - 《Python数据分析与挖掘实战》提取码：`8qjq`
    - 《B站-七周成为数据分析师》提取码：`iw7k`
- **IT-eBOOK 电子书合集**：[https://github.com/maguowei/IT-eBOOK](https://github.com/maguowei/IT-eBOOK)（含《利用Python进行数据分析》提取码 `ug4m`、《数据科学入门》提取码 `amwu`）
- Pandas 官方中文/英文文档：[https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
