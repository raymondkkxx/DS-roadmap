# 1.2 React — 动态数据表格、状态管理与可复用 BI 组件架构

> **在整体路线中的定位**：React 是自动化 BI Agent 前端的组件基石。数据科学场景下的前端核心痛点在于**高性能大数据表格渲染（TanStack Table）、复杂多维筛选器状态联动、以及图表与对话面板的组件解耦**。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/React_Official_Documentation_Index_llms.txt` | 官方文档索引 | React 官方文档的 `llms.txt` 索引清单，可快速定位 Hooks、Effects 与并发渲染主题。 |
| `EN/table` | 核心组件库源码 | `TanStack/table`（原 React Table）完整源码与 `examples/react/` 实战示例，掌握 Headless UI 表格的虚拟滚动、列固定、排序与聚合。 |
| `EN/shadcn-admin` | 看板实战模板 | 基于 React + Vite + `shadcn/ui` + TanStack Table 的管理后台模板，结构清晰、无 Next.js 服务端耦合，适合纯前端原型验证。 |
| `EN/bulletproof-react` | 工程架构指南 | 业界公认的 React 生产级项目架构最佳实践（Feature-based 分层、API 层封装、状态管理与测试规范）。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Node.js `>= 18.18`、`pnpm` 或 `npm`。
- **Step 1（预计 3 小时）：大型 React 项目分层规范**
  - 阅读 `EN/bulletproof-react/docs/` 下的 `project-structure.md`、`api-layer.md`、`state-management.md`，建立 Feature 模块化思维。
- **Step 2（预计 4 小时）：攻克 TanStack Table 动态表格**
  - 浏览 `EN/table/examples/react/` 中的 `basic`、`sorting`、`filters`、`virtualized-rows` 示例（BI Agent 返回成千上万行明细数据时必须依赖虚拟滚动）。
- **Step 3（预计 3 小时）：运行与改造 `shadcn-admin`**
  ```powershell
  cd "1.2-React\EN\shadcn-admin"
  pnpm install
  pnpm dev
  ```
  - 重点查看 `src/features/tasks/` 或 `users/` 中的表格工具栏与多条件筛选组件封装。

### 3. 英文线阶段通关自检标准
- [ ] 能使用 `TanStack Table` 编写一个支持**动态列定义（Columns 从后端 SQL 查询结果动态生成）**的通用结果表组件。
- [ ] 能解释为何在 BI 看板中需要区分 Server State（如 React Query 管理接口缓存）与 Client State（如筛选面板开关）。
- [ ] 能按照 `bulletproof-react` 的目录规范组织 `features/bi-chat/` 和 `features/dashboard/` 模块。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/react` | 中文文档仓库 | React 核心概念、Hooks 用法与实战要点的中文学习资料，适合快速查阅基础概念与中文术语对照。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：阅读 `ZH/react` 中的核心章节（JSX、State 与生命周期、Hooks：`useState`/`useEffect`/`useMemo`/`useCallback`），重点理解 `useMemo` 在大数据表格与图表配置计算中的防抖/性能优化作用。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰区分受控组件与非受控组件，并熟练使用 `useMemo` 缓存昂贵的图表 Option 转换逻辑，避免每次对话流式更新都触发整个 ECharts 重绘。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **React 官方源码仓库**：[https://github.com/facebook/react](https://github.com/facebook/react)
  - **推荐切入模块**：
    - `packages/react-reconciler/src/`：理解 Fiber 架构、并发更新优先级调度（Lane 模型），明白流式数据高频更新时如何避免 UI 卡顿。
    - `packages/react/src/ReactHooks.js`：Hooks 链表挂载与调度入口。

### 2. 外部文档与扩展链接
- React 官方中文文档：[https://zh-hans.react.dev/](https://zh-hans.react.dev/)
- TanStack Table 官方文档：[https://tanstack.com/table/latest](https://tanstack.com/table/latest)
