# 6.2 Causal Inference — 因果推断理论与 DoWhy / EconML 业务归因实战

> **在整体路线中的定位**：当业务无法做随机 A/B 实验（如全量发券、历史政策评估、大客户运营、恶意刷单治理）时，普通相关性分析极易被混淆变量（Confounder）误导。因果推断（**DID 双重差分、PSM 倾向得分匹配、合成控制、Uplift Model 异质性处理效应**）是资深数据科学家不可替代的核心业务壁垒。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/Introduction_to_Causal_Inference-Dec17_2020-Neal.pdf` | 开源经典教材 PDF | Brady Neal《Introduction to Causal Inference》完整 PDF 电子书，系统讲解因果图（DAG）、潜在结果框架、后门准则、IV、DID 与因果发现。 |
| `EN/dowhy` | 微软因果推断库 | PyWhy/Microsoft `DoWhy` 完整源码与 `docs/source/example_notebooks/`，主打四步法：**建模（Model DAG）-> 识别（Identify）-> 估计（Estimate）-> 反驳检验（Refute）**。 |
| `EN/EconML` | 微软异质性效应库 | PyWhy/Microsoft `EconML` 完整源码与 `notebooks/`，专注 Double Machine Learning (DML)、Causal Forest 与 **Uplift Model（精准营销发券增益建模）**。 |
| `EN/mixtape` | 计量经济学实战库 | Scott Cunningham《Causal Inference: The Mixtape》官方配套代码与数据集（含 DID、合成控制 Synthetic Control、RDD 断点回归）。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`dowhy`、`econml`、`scikit-learn`、`statsmodels`、`jupyter`。
- **Step 1（预计 4 小时）：夯实潜在结果与因果图基础**
  - 通读 `EN/Introduction_to_Causal_Inference-Dec17_2020-Neal.pdf` 第 1~4 章与第 7 章（Difference-in-Differences），理解混淆偏差（Confounding）与对撞偏差（Collider Bias）。
- **Step 2（预计 4 小时）：DoWhy 四步法与反驳检验实战**
  - 运行 `EN/dowhy/docs/source/example_notebooks/` 中的基础案例与 PSM/DID 示例，重点掌握 `refute_estimate`（安慰剂检验 Placebo Treatment、随机共同原因检验），这是防止得出伪因果结论的工程护栏。
- **Step 3（预计 4 小时）：EconML Uplift Model 精准营销实战**
  - 运行 `EN/EconML/notebooks/` 中的 `CustomerSegmentation` 或 `Double Machine Learning` 案例，学习如何识别“对发券敏感的 Persuables 人群”而非盲目全量补贴。

### 3. 英文线阶段通关自检标准
- [ ] 能向业务方解释清楚“高活跃用户领券后复购高，不代表发券有效”（选择偏差 Selection Bias），并画出对应的因果 DAG 图。
- [ ] 能使用 `DoWhy` 完成一个观测数据的因果效应估计，并至少跑通 2 种 Refutation 反驳检验。
- [ ] 能使用 `EconML` 的 `CausalForestDML` 或 `LinearDML` 估计不同用户分群的 CATE（条件平均处理效应），输出营销 ROI 最优投放人群包。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/python-causality-handbook-zh` | 经典中文译本 | 《因果推断：献给求真敢为者》（*Causal Inference for the Brave and True*）完整中文翻译与 Python 代码，文风幽默通俗，直击业务直觉。 |
| `ZH/casual-inference` | 中文实战教程 | Datawhale《因果推断：理论与 Python 实现》开源项目，结合 Judea Pearl 因果之梯与国内互联网业务案例讲解。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 6 小时）**：按章节精读 `ZH/python-causality-handbook-zh`，依次攻克：相关性与因果、因果图、倾向得分匹配（PSM）、双重差分（DID）、合成控制法（Synthetic Control）与 Uplift 建模。
- **Step 2（预计 3 小时）**：对照 `ZH/casual-inference` 复盘核心公式与代码练习。

### 3. 中文线阶段通关自检标准
- [ ] 能独立判断一个无实验历史活动更适合用 DID（需满足平行趋势假设）、PSM（可观测混淆变量丰富）还是合成控制法（单城市/单渠道宏观干预）。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **DoWhy 核心估计与反驳模块**：`EN/dowhy/dowhy/`（已落盘，重点阅读 `causal_model.py` 与 `causal_refuters/`）。
- **EconML DML 与 Causal Forest 实现**：`EN/EconML/econml/dml/`（已落盘）。

### 2. 外部免费电子书与扩展链接
- **《Causal Inference: What If》（Hernán & Robins, Harvard 官方免费版）**：[https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/)
- **《Causal Inference: The Mixtape》（Scott Cunningham 官方免费 HTML 版）**：[https://mixtape.scunning.com/](https://mixtape.scunning.com/)
- **《Causal Inference for the Brave and True》（英文原版在线阅读）**：[https://matheusfacure.github.io/python-causality-handbook/landing-page.html](https://matheusfacure.github.io/python-causality-handbook/landing-page.html)
