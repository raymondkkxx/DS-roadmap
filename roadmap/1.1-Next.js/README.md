# 1.1 Next.js — BI Agent 前端全栈与流式对话交互层

> **在整体路线中的定位**：Next.js（App Router）承担自动化 BI Agent 的**前端门户与 BFF（Backend-for-Frontend）层**，负责承载数据看板路由、服务端渲染首屏加速、以及与 FastAPI 后端对接的 **SSE 流式对话交互（Streaming UI）**，让你不再局限于静态 SQL 报表，而是交付可对话、可下钻的交互式 BI 产品。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/Next_js_Official_Full_Documentation_llms-full.txt` | 官方全量文档 | Next.js App Router、Server Components、Route Handlers、Streaming 的官方完整 Markdown 文档，适合离线检索或喂给本地 AI 助手辅助编码。 |
| `EN/next-shadcn-dashboard-starter` | 实战模板仓库 | 基于 Next.js App Router + `shadcn/ui` + **TanStack Table** 的生产级后台看板脚手架，含 URL 搜索参数状态同步（`nuqs`）、筛选分页表格与多图表布局。 |
| `EN/chatbot` | 流式对话模板 | Vercel 官方 AI Chatbot（`vercel/ai-chatbot`）源码，完整演示 **SSE 流式文本输出、Tool Calling UI 渲染（在对话中嵌入图表/表格卡片）** 与对话持久化。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Node.js `>= 18.18`（推荐 LTS 20+）、`pnpm` 或 `npm`。
- **Step 1（预计 2 小时）：App Router 与 Streaming 核心概念**
  - 检索 `EN/Next_js_Official_Full_Documentation_llms-full.txt` 中的 `App Router`、`Server and Client Components`、`Streaming` 章节。
- **Step 2（预计 4 小时）：跑通 BI 看板脚手架**
  ```powershell
  cd "1.1-Next.js\EN\next-shadcn-dashboard-starter"
  pnpm install
  pnpm dev
  ```
  - 重点阅读 `src/features/` 下的 DataTable 实现，理解服务端分页与筛选参数如何驱动数据看板刷新。
- **Step 3（预计 4 小时）：拆解流式对话与 Tool Calling UI**
  ```powershell
  cd "1.1-Next.js\EN\chatbot"
  pnpm install
  # 参考 .env.example 配置环境变量后启动
  pnpm dev
  ```
  - 重点研究对话消息流中如何将后端返回的 JSON（如 SQL 结果、ECharts 配置）渲染为自定义 React 卡片组件。

### 3. 英文线阶段通关自检标准
- [ ] 能够解释 React Server Components (RSC) 与 Client Components 的边界，并合理拆分 BI 看板页面与交互式图表组件。
- [ ] 能在 `next-shadcn-dashboard-starter` 中新增一个路由页面，接入模拟指标 API 并渲染支持排序/筛选的动态表格。
- [ ] 能复用 `chatbot` 的流式消息框架，将流式文字输出与结构化图表卡片（Artifact/Tool Result）在同一对话气泡中无缝渲染。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/nextjs-learn-cn` | 官方中文教程 | Next.js 官方 App Router 财务 Dashboard 全栈教程中文翻译版，从零构建带登录鉴权、动态路由与数据查询的看板应用。 |
| `ZH/nextjs-tutorial` | 中文实战笔记 | 面向中文开发者的 Next.js 全栈开发实践教程，梳理路由约定、数据获取与常见工程坑点。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：系统阅读 `ZH/nextjs-learn-cn` 各章节 Markdown 文档，跟随官方财务 Dashboard 案例理解布局嵌套（Layout）、加载态骨架屏（`loading.tsx`）与服务端数据请求。
- **Step 2（预计 2 小时）**：对照 `ZH/nextjs-tutorial` 复盘 App Router 与 Pages Router 的差异，整理一份适用于 BI 项目的目录规范。

### 3. 中文线阶段通关自检标准
- [ ] 能独立使用 Next.js App Router 搭建包含侧边栏导航、多指标卡和动态明细页的 BI 看板骨架。
- [ ] 掌握 `loading.tsx` 与 `error.tsx` 在慢查询（如复杂 OLAP SQL 执行期间）下的优雅降级与加载态展示。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **Next.js 官方源码仓库**：[https://github.com/vercel/next.js](https://github.com/vercel/next.js)
  - **推荐切入模块**：
    - `packages/next/src/server/app-render/`：理解 App Router 服务端流式渲染（Streaming SSR）与 RSC Payload 序列化机制。
    - `packages/next/src/client/components/`：理解客户端路由缓存与水合（Hydration）调度。

### 2. 外部文档与扩展链接
- Next.js 官方在线文档：[https://nextjs.org/docs](https://nextjs.org/docs)
- Next.js Learn 中文在线阅读：[https://qufei1993.github.io/nextjs-learn-cn/](https://qufei1993.github.io/nextjs-learn-cn/)
- Vercel AI SDK 官方文档（流式对话核心库）：[https://sdk.vercel.ai/docs](https://sdk.vercel.ai/docs)
