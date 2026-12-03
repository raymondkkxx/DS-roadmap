# 5.1 ECharts — 动态业务图表配置、React 集成与 AI 自动绘图

> **在整体路线中的定位**：在自动化 BI Agent 中，LLM 不应直接“画图片”，而应输出**结构化的图表意图或标准 `ECharts Option JSON`**，由 React/Next.js 前端通过 `echarts-for-react` 动态渲染出支持 Tooltip 悬浮、缩放与下钻的交互式商业图表（漏斗、留存热力图、归因瀑布图、时序异动标记）。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/echarts-for-react` | React 封装库 | 最常用的 Apache ECharts React 组件封装源码，掌握 `ReactECharts` Props、`notMerge` 更新策略与图表点击事件回调（用于下钻）。 |
| `EN/echarts-examples` | 官方图表示例库 | Apache ECharts 官方全量图表示例源码（折线、柱状、漏斗、桑基图、热力图、自定义系列等配置模板）。 |
| `EN/nightmend` | 全栈看板实战 | React 19 + Apache ECharts 6 + FastAPI 全栈监控与分析看板项目，演示前后端联调渲染动态 ECharts 图表。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Node.js `>= 18`、`echarts`、`echarts-for-react`。
- **Step 1（预计 3 小时）：掌握 ECharts Option 核心 Schema**
  - 浏览 `EN/echarts-examples/public/examples/ts/`，重点提取 5 类高频业务分析图表模板：`line`（带 `markPoint`/`markArea` 异动区间高亮）、`bar`（堆叠与同比双轴）、`funnel`（转化漏斗）、`heatmap`（留存矩阵）、`sankey`（用户路径流向）。
- **Step 2（预计 3 小时）：React 组件封装与动态下钻**
  - 阅读 `EN/echarts-for-react/src/`，并参考 `EN/nightmend` 的前端图表组件，实现一个接收后端 `option` JSON 的通用 `<DynamicChart option={...} onPointClick={...} />` 组件。

### 3. 英文线阶段通关自检标准
- [ ] 能用 JSON Schema（配合模块 `3.3-Instructor`）约束 LLM 输出标准 ECharts `dataset` + `series` 配置，并在 React 中零报错渲染。
- [ ] 能为时序折线图配置 `markArea` / `markPoint`，自动高亮指标异动时间点。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/pyecharts` | Python ECharts 绑定 | 国内最流行的 Python ECharts 开源库，支持在 FastAPI/Jupyter 后端直接用 Python 链式构造图表并调用 `.dump_options()` 导出给前端。 |
| `ZH/Echarts-Demo` | 中文大屏模板 | 包含多种业务场景大屏适配方案与常用中文图表配置 Demo。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：学习 `ZH/pyecharts` 的链式语法与 `dump_options()` 机制——这是 Python DS 转型期间最快将 Pandas 分析结果直接转化为前端 ECharts JSON 的桥梁。
- **Step 2（预计 2 小时）**：参考 `ZH/Echarts-Demo` 中的配色主题、ToolTip 格式化函数与自适应布局写法。

### 3. 中文线阶段通关自检标准
- [ ] 能在 Python 中将一段 Pandas `groupby` 结果通过 `pyecharts` 或模板字典直接序列化为前端可用的 ECharts `option` JSON。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **Apache ECharts 官方源码仓库**：[https://github.com/apache/echarts](https://github.com/apache/echarts)
  - **推荐切入模块**：
    - `src/coord/cartesian/` & `src/chart/line/`：理解坐标系布局与大数据量降采样（`sampling: 'lttb'`）渲染机制。
- **ZRender（ECharts 底层 Canvas/SVG 渲染引擎）**：[https://github.com/ecomfe/zrender](https://github.com/ecomfe/zrender)

### 2. 外部文档与扩展链接
- Apache ECharts 官方配置项手册（中文）：[https://echarts.apache.org/zh/option.html](https://echarts.apache.org/zh/option.html)
- PyECharts 官方中文文档：[https://pyecharts.org/#/zh-cn/intro](https://pyecharts.org/#/zh-cn/intro)
