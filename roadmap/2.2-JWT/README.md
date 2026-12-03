# 2.2 JWT — 身份认证、RBAC 角色控制与行/列级数据权限隔离

> **在整体路线中的定位**：企业级 BI Agent 绝不能“裸奔”——不同部门只能看各自区域的销售数据，敏感列（如手机号、成本价）必须对普通运营脱敏。本模块解决 **FastAPI 集成 JWT 认证、RBAC 权限校验、以及将用户权限动态注入 Text-to-SQL / 行列级过滤条件** 的核心安全问题。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `EN/FastAPI-Authentication` | JWT+RBAC 模板 | 生产级 FastAPI 安全认证模板，包含 Access/Refresh Token、HttpOnly Cookie 与 4 级 RBAC（USER/SUPPORT/MANAGER/ADMIN）实现。 |
| `EN/fastapi-users` | 用户管理库源码 | FastAPI 生态最成熟的开源用户与权限管理库，内置 JWT、OAuth2 策略与可插拔数据库适配器。 |
| `EN/casbin-pycasbin` | 细粒度权限引擎 | Apache Casbin 的 Python 实现，支持 ACL、RBAC、ABAC（基于属性的访问控制），非常适合表达“华东区经理仅可查 region='East' 数据”的策略规则。 |

### 2. 英文线学习与实操顺序
- **环境依赖**：Python `>= 3.10`、`pyjwt` / `python-jose`、`passlib[bcrypt]`、`casbin`。
- **Step 1（预计 3 小时）：JWT 与依赖注入鉴权链路**
  - 阅读 `EN/FastAPI-Authentication` 中的安全模块，理解 Access Token（短效）与 Refresh Token（长效）的签发、校验与刷新流程。
- **Step 2（预计 2 小时）：用 `Depends` 实现 RBAC 角色拦截**
  - 学习 `EN/fastapi-users` 中的 `current_active_user` / `current_superuser` 依赖工厂模式。
- **Step 3（预计 3 小时）：结合 Casbin 设计行/列级数据权限**
  - 阅读 `EN/casbin-pycasbin/examples/` 中的 `abac_model.conf` 和 `rbac_with_domains_model.conf`，设计一个权限策略：在 BI Agent 生成 SQL 后，由后端强制附加 `WHERE dept_id = current_user.dept_id`（可联动模块 4.1 `sqlglot` AST 注入）。

### 3. 英文线阶段通关自检标准
- [ ] 能独立实现 `/auth/login`、`/auth/refresh`、`/auth/me` 接口，并在 Swagger UI 中通过 Bearer Token 调试受保护路由。
- [ ] 能编写 `require_role("analyst")` 依赖注入函数，对未授权角色返回标准 `403 Forbidden`。
- [ ] 能设计一套“用户 JWT Claims -> Casbin/ABAC 策略 -> SQL 行级过滤条件”的端到端数据隔离方案，确保 LLM 无法越权查询敏感表或敏感列。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 本地目录/文件名 | 类型 | 核心价值与学习重点 |
| :--- | :--- | :--- |
| `ZH/FastAPI-Template` | 中文清洁架构模板 | 采用三层清洁架构（API -> Service -> Repository -> Model）的 FastAPI 实战模板，内置 JWT 认证、RBAC 权限控制与 Redis 限流。 |

### 2. 中文线学习与实操顺序
- **Step 1（预计 3 小时）**：克隆或打开 `ZH/FastAPI-Template`，阅读其 `README.md` 与 `app/core/security.py`、`app/api/deps.py`，掌握国内团队常用的分层解耦写法与 JWT 黑名单（Redis 注销）机制。

### 3. 中文线阶段通关自检标准
- [ ] 能在 `ZH/FastAPI-Template` 的架构基础上新增一个业务资源角色，并验证 Token 过期、签名篡改与无权限访问的拦截行为。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 1. 核心框架内核源码推荐
- **PyJWT 官方源码仓库**：[https://github.com/jpadilla/pyjwt](https://github.com/jpadilla/pyjwt)
  - **推荐切入模块**：`jwt/api_jwt.py` 与 `jwt/algorithms.py`，理解 HS256 对称签名与 RS256 非对称签名的校验原理与常见安全漏洞（如 `alg=none` 防护）。

### 2. 外部文档与扩展链接
- JWT 官方标准调试器：[https://jwt.io/](https://jwt.io/)
- Apache Casbin 官方中文文档（RBAC/ABAC 模型指南）：[https://casbin.org/zh/docs/overview](https://casbin.org/zh/docs/overview)
