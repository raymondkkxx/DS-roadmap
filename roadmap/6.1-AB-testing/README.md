# 6.1 A/B Testing — 实验设计、样本量评估、SRM 校验与 CUPED 方差缩减

> **在整体路线中的定位**：摆脱“取数工具人”的核心在于用实验科学评估业务决策。本模块覆盖从 **实验前样本量计算（MDE/Power）、分流一致性哈希、实验中 AA/SRM 样本比例失衡校验，到实验后 CUPED 方差缩减（用实验前数据提升灵敏度）与开源实验平台架构**。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/abx-next` | Python 实验工具库 | 现代 A/B 测试 Python 实用库，内置 **CUPED/CUPAC 方差缩减**、SRM（Sample Ratio Mismatch）卡方校验、Switchback 实验与功效模拟。 |
| `EN/Blog-Posts` | 实战 Notebooks | Matteo Courthoud 的数据科学硬核博客源码，含 `cuped.ipynb`、序贯检验与实验因果推断实战代码。 |
| `EN/growthbook` | 开源实验平台 | 企业级开源 Feature Flag + A/B 实验平台完整源码，支持贝叶斯与频率学派双重统计引擎及 SQL 数据仓库直连。 |
| `EN/experimentation-resources` | 论文与书单导航 | 汇总微软、Airbnb、Netflix、Booking.com 等一线大厂实验平台经典论文与常见陷阱避坑指南。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`scipy`、`statsmodels`、`numpy`、`pandas`、`jupyter`。
- **Step 1（预计 3 小时）：实验设计基石与陷阱规避**
  - 阅读 `EN/experimentation-resources` 中的必读索引（重点关注 Peeking 问题/多重检验校正、Network Effect、Novelty Effect 与 SRM 排查）。
- **Step 2（预计 4 小时）：动手实现 SRM 校验与 CUPED 方差缩减**
  - 运行 `EN/Blog-Posts` 中的 CUPED Notebook 与 `EN/abx-next` 源码，理解为什么 $Y_{cuped} = Y - \theta (X - \bar{X})$ 能保持无偏性的同时大幅缩小方差，从而缩短实验周期。
- **Step 3（预计 3 小时）：拆解工业级实验平台**
  - 浏览 `EN/growthbook/packages/stats/` 中的 Python 统计引擎源码，观察平台如何自动生成针对 ClickHouse/DuckDB/BigQuery 的指标聚合 SQL 并输出置信区间。

### 3. 英文线阶段通关自检标准
- [ ] 能用 Python 独立编写函数：给定基线转化率、MDE、$\alpha=0.05$、$1-\beta=0.8$ 计算所需最小样本量，并在实验上线后用卡方检验排查 SRM。
- [ ] 能在真实或模拟数据集上应用 CUPED，对比引入实验前协变量前后的标准误缩减比例（Variance Reduction %）。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/exp-readings` | 大厂实验阅读清单 | 精选 Netflix、Airbnb、Google、Microsoft 实验方法论与面试/落地核心主题索引，适合按主题系统补全理论盲区。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：结合 `ZH/exp-readings` 的主题分类（分层正交实验设计、双重差分与实验结合、长短期效应评估），整理一份面向业务方的《A/B 实验 SOP 评审清单》。

### 3. 中文线阶段通关自检标准
- [ ] 面对业务方“实验跑了 3 天已经显著了能不能提前全量”的灵魂拷问，能从 Peeking 膨胀 I 类错误率与周期效应（Weekend Effect）角度给出专业且可落地的解答。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **GrowthBook 统计引擎源码**：`EN/growthbook/packages/stats/gbstats/`（已落盘，推荐精读 CUPED、Regression Adjustment 与 Sequential Testing 实现）。
- **Statsmodels 统计检验模块**：[https://github.com/statsmodels/statsmodels](https://github.com/statsmodels/statsmodels)

### 2. 外部经典书籍与扩展链接
- Ron Kohavi《Trustworthy Online Controlled Experiments》官方配套网站：[https://experimentguide.com/](https://experimentguide.com/)
- GrowthBook 官方文档：[https://docs.growthbook.io/](https://docs.growthbook.io/)
