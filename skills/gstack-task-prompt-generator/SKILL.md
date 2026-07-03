---
license: MIT
name: gstack-task-prompt-generator
description: 🚀 GStack 任务模板生成器 v3.8 — 根据 TODOLIST、验证报告、阻塞问题等 MD 文档，自动生成 WorkBuddy 原生 Task() 格式模板。**v3.4更新：Hook 兼容——Step 6 "同步 Gbrain" 标注 PostToolUse Hook 已自动处理，避免重复 sync。**
compatibility: requires python-3.13, cbm, mempalace-mcp, d2
version: "3.8.0"
author: data-governor
keywords:
  - gstack
  - todolist
  - prompt-template
  - teams
  - openclaw
  - task-format
  - skill-generator
  - verification-report
  - jump-link
  - workflow-organization
  - node-consolidation
  - sql-optimization
  - pre-deployment-gate
triggers:
  - 生成模板
  - 任务模板
  - GStack 模板
  - 聊天模板
  - TODOLIST 生成
  - 生成 GStack 工作流
  - 生成聊天框输入
  - gstack-task-prompt-generator
update_history:
  - "3.5.0 (2026-06-26): 🔗 CBM 四系统集成——Skill 映射表新增 codebase-memory-mcp (trace_path/search_graph/detect_changes) 和 mempalace_kg_query；角色映射新增 code-architect；模板生成时自动引用 CBM 代码结构查询。"
 
  - "3.4.0 (2026-06-22): 🔌 Hook 兼容——Step 6「同步 Gbrain」标注 PostToolUse Hook 已自动处理 wiki 变更后 sync+embed；Agent 改为 stats 验证替代手动 sync。适配知识体系 Hook 化迁移 (v5.1.4+)。"
  - "3.3.0 (2026-06-17): ⚠️ MANDATORY——每个生成的模板末尾强制嵌入「📋 任务完成后必做」块（更新TODOLIST状态+文件跳转关联+写验证报告+更新LLM Wiki）。模板头部新增「⚠️ 模板使用铁律」警告。校验矩阵新增「收尾检查」维度。Skill 自检: 未嵌入→自动追加。"
  - "3.2.0 (2026-06-04): 新增 sql-optimizer 角色 + SQL 预部署优化门禁。Skill映射新增 odps-sql-generate + hologres-query-optimizer。校验矩阵新增SQL性能维度(10维: MC分区/JOIN/Holo DK/PQE/交叉影响)。新增模板4(SQL优化审查模板)。角色规范: D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md"
  - "3.1.0 (2026-05-28): 新增 Flink SQL 铁律: @resource_reference 每行一个(禁止合并) + VVR 11.6 JDBC Connector 不支持 sink.on-conflict-action(必须用 Hologres connector)。校验矩阵新增 2 维。踩坑: tag_v2 节点 JDBC sink 部署失败 + 多 JAR 合并引用 DataWorks 不识别。"
  - "2.8.0 (2026-05-26): 新增数据治理规范校验维度(M1-M6: 分层合规/命名规范/粒度声明/维度反规范化)"
  - "2.7.0 (2026-05-26): 新增「生成前校验阶段」——从TODOLIST生成Task前先用LLM Wiki和Gbrain交叉校验(5维: Skill选型/权重参数/架构约束/数据源正确性/历史踩坑)；如发现偏差则在模板顶部注入警告块"
  - "2.6.0 (2026-05-25): Skill架构升级——Skill映射表全面更新(旧data-ops→新dw-*)；新增LLM Wiki更新步骤；新增Gbrain搜索集成选项；新增「任务完成必做」第5项(更新LLM Wiki)和第6项(同步Gbrain)"
  - "2.5.0 (2026-05-14): 新增「任务完成必做规范(MANDATORY)」——每个Task完成后必须写验证报告、更新TODOLIST状态、保存SQL文件、加跳转链接关联"
  - "2.4.0 (2026-05-08): 新增「阻塞处理规约：手动操作手册生成(MANDATORY)」，遇到阻塞时必须先查官方文档→生成MD操作手册→指引用户手动操作；新增模板4：手动操作手册模板；修复重复的第8条"
  - "2.3.0 (2026-04-30): 引用文档一律使用 file:/// 跳转链接格式，提升实用性；注意事项新增第8条"
  - "2.2.0 (2026-04-29): 新增「任务编排策略：优先并行，按依赖串行」，包含依赖识别规则、编排决策流程、模板表达方式、常见反模式"
  - "2.1.0 (2026-04-29): 同步到 D:/gstack_tems/gstack_worktree/，更新 Skill 映射使用 aliyun-* 系列，更新参考文档路径"
  - "1.0.0 (2026-04-??): 初始版本"
reference_doc:
  - "D:/gstack_tems/gstack_worktree/阿里云大数据团队协作指南.md"
  - "D:/gstack_tems/gstack_worktree/gstack团队协作指南.md"
  - "D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md"
  - "D:/gstack_tems/gstack_worktree/docs/ALIYUN_DATA_TEAM.md"
metadata:
  version: "3.8.0"
team: gstack
compatibility: requires python-3.13, cbm, mempalace-mcp, d2

metadata:
  
version: "3.8.0"  team: "gstack"

---

# GStack 任务模板生成器 v3.2

> ⚠️ **v3.2 重要更新**: 新增「SQL 预部署优化门禁」MANDATORY阶段
> - 从全局宏观视角（MaxCompute + Hologres + Flink 交叉分析）做预部署 SQL 优化
> - 杜绝"API SQL 太复杂上线后变慢再救火"的反模式
> - 新增角色: `sql-optimizer` (SQL优化工程师)
> - 新增 Skill: `Alibabacloud Odps Sql Generation` + `Hologres Query Optimizer`
> - 参考文档: [sql-optimizer角色规范](file:///D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md)

根据 MD 文档（ TODOLIST、验证报告、阻塞问题、改造方案）自动生成 WorkBuddy 聊天框一次性输入模板。

## 核心功能

| 功能 | 说明 |
|:-----|:-----|
| **TODOLIST 解析** | 读取 TODOLIST.md，生成 GStack Teams 派发模板 |
| **验证报告解析** | 读取验证报告，生成 Investigation + 修复模板 |
| **阻塞问题提取** | 提取阻塞项，生成 Office Hours 评估模板 |
| **改造方案解析** | 读取改造方案，生成 CEO Review + Teams 执行模板 |
| **组合工作流** | 自动组合 OpenClaw + Teams + Skill 模板 |
| **模板文件保存** | 自动在当前工作空间创建 `gstack-templates/` 文件夹并保存 MD 文件 |
| **收纳规划** | 🆕 v3.0: 执行前设计 workflow 树，模板嵌入收纳指令，杜绝节点散落 |
| **第一性原理驱动** | 🆕 v3.6: 所有设计/调试/架构任务 prompt 自动追加「从第一性原理出发」 |
| **对抗式审查** | 🆕 v3.6: 完成开发后多Agent并发对抗式审查, 主动寻找边界漏洞 |
| **双Agent投票审查** | 🆕 v3.7: DDL/表迁移/PROD部署类模板自动生成2个并行reviewer, 独立审查后由architect对比分歧 |
| **SQL 优化预检** | 🆕 v3.2: 预部署 SQL 性能门禁，MC+Holo 双引擎 + 交叉影响分析 |

## 通信格式（v2.0 核心变化）

### Task() 格式（替代旧版 @mention）

```javascript
// 旧格式（v1.0，已废弃）
@realtime-engineer 开发 Flink 任务

// 新格式（v2.0）
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## 任务：开发 Flink 实时任务

### 具体任务
- 开发 Tag 推荐 Flink Job
- 开发 Region 推荐 Flink Job

### Skill参考
aliyun-realtime

### 输出要求
- 代码提交
- 部署验证
`)
```

### SendMessage 格式（替代钉钉通知）

```javascript
// Agent 间通信
SendMessage(
  type="message",
  recipient="data-governor",
  content="Flink任务开发完成，申请数据质量评审",
  summary="任务完成通知"
)
```

## 格式兼容：Task() ↔ TaskCreate() 映射

> **两种格式服务于不同场景，不是冲突。**

gstack 生成的 `Task(name=..., team_name="gstack-team", prompt=...)` 是**聊天框粘贴格式**，适合用户手动复制到 WorkBuddy 聊天输入框。superpowers 系列技能（executing-plans、dispatching-parallel、subagent-driven）使用 `TaskCreate(subject=..., description=..., activeForm=...)` 是**API 调用格式**，供 AI agent 内部调度。

| 字段 | Task() 聊天格式 | TaskCreate() API 格式 |
|------|----------------|----------------------|
| 任务标识 | `name="realtime-engineer"` | `subject="[Step N] ..."` |
| 任务详情 | `prompt="..."` | `description="..."` |
| 状态 UI | — | `activeForm="Executing ..."` |
| 团队 | `team_name="gstack-team"` | 由执行上下文继承 |

**消费 gstack 模板时**：
1. 用户手动粘贴 → 直接用 Task() 格式
2. superpowers-executing-plans 消费 → 将 `name` 映射为 `subject`，`prompt` 映射为 `description`，自动生成 `activeForm`
3. superpowers-dispatching-parallel 消费 → 同上，外加从模板注释中的依赖标注直接读取依赖图

---

## 使用方式

### 方式一：直接对话触发

```
生成 GStack 任务模板：[文档路径或描述]
```

例如：
```
生成 GStack 任务模板：[N6.2-TODOLIST](file:///d:/real_time_recommendation_space/documents/N6.2-TODOLIST.md)
```

### 方式二：基于描述生成

```
生成 GStack 任务模板：
- 任务：N6.2 三维度推荐 Flink Job 开发
- 角色：realtime-engineer
- Skill：`aliyun-realtime`, `aliyun-offline`
- 依赖：N6.1 已完成
```

### 方式三：组合工作流生成

```
使用 GStack 组合工作流：
1. 评估 N6.2 + N6.3 模块是否值得做
2. 评审技术方案
3. 并行开发
4. 复盘
```

## 输出模板类型

### 模板1：Teams 派发模板（v2.0）

```javascript
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## 任务：N6.2 三维度推荐 Flink Job

### Skill 参考
[从 aliyun-realtime 提取]
[从 aliyun-offline 提取]

### 具体任务
[从 TODOLIST 提取]

### 输出要求
[明确产出物]
`)
```

### 模板2：组合工作流模板（v2.0）

```markdown
## GStack 组合工作流

### Step 1: Office Hours
@gstack-openclaw-office-hours
[评估内容]

### Step 2: CEO Review
@gstack-openclaw-ceo-review
[评审内容]

### Step 3: Teams 派发
Task(name="realtime-engineer", prompt=`[任务 + Skill]`)
Task(name="offline-engineer", prompt=`[任务 + Skill]`)
```

### 模板3：手动操作手册模板（v2.4 新增）

当阻塞问题需要用户通过**控制台/UI手动操作**时，生成此模板指引用户操作：

````markdown
# [任务名] 手动操作手册

> **生成时间**: 2026-05-08
> **阻塞原因**: [简要说明阻塞根因]

---

## 1. 问题背景

[描述问题的上下文、影响范围、为什么无法通过API/CLI自动化]

## 2. 官方文档

- [官方帮助文档标题1](https://help.aliyun.com/...)
- [官方帮助文档标题2](https://help.aliyun.com/...)

> ⚠️ **建议先阅读官方文档**，本手册是官方文档的提炼+环境特定参数。

## 3. 前置条件

- [ ] 拥有 Aliyun RAM 账号，具备 DataWorks 管理员权限
- [ ] 已登录阿里云控制台 (https://home.console.aliyun.com)
- [ ] [其他前置条件]

## 4. 操作步骤

### Step 1: 进入[模块]

1. 打开阿里云控制台 → [产品名]
2. 导航到 [具体页面]
3. 截图参考: [截图说明]

### Step 2: 找到[目标]

1. 在列表中找到 `[具体名称]` (ID: `[ID]`)
2. 点击 [操作按钮]

### Step 3: 配置[参数]

| 字段 | 值 | 说明 |
|:-----|:----|:------|
| [参数1] | [值] | [说明] |
| [参数2] | [值] | [说明] |

---

## 5. 验证

完成操作后，通过以下方式验证：

```bash
[验证命令/查询SQL]
```

预期结果： [描述正确的结果]

---

## 6. 阻塞解除后

操作完成后，通知[角色]，可继续执行：
- [后续任务1]
- [后续任务2]

---

## 7. 常见问题

| 问题 | 排查方法 |
|:-----|:---------|
| [问题1] | [排查方法] |
| [问题2] | [排查方法] |
````

### 模板4：SQL 优化审查模板（v3.2 新增）

当任务涉及 SQL 变更（DDL/DML/DQL）时，**必须**在部署前插入 sql-optimizer 审查。与 reviewer（代码评审）并行执行。

```javascript
// ========== SQL 预部署优化门禁 ==========
Task(name="sql-optimizer", team_name="gstack-team", prompt=`
## 任务：SQL 预部署优化审查

### Skill 参考
Alibabacloud Odps Sql Generation:
- MaxCompute DDL/DML/DQL 优化（分区裁剪/JOIN策略/窗口函数/生命周期）
- text2sql 原则、错误诊断

Hologres Query Optimizer:
- EXPLAIN ANALYZE 执行计划分析
- distribution_key / clustering_key / bitmap_index 策略
- PQE→HQE 改写、GUC 参数调优

### 审查范围
1. **DDL 变更**: [列出涉及的表/视图 DDL]
2. **DML 变更**: [列出涉及的 INSERT/UPDATE/DELETE]
3. **DQL 变更**: [列出涉及的查询 SQL，特别是 API 查询]
4. **Flink Sink**: [列出涉及的 Flink Sink 表]

### Phase 1: 单引擎优化
- MaxCompute: 分区裁剪、JOIN 策略（MAPJOIN hint）、全表扫描检测、数据倾斜检查
- Hologres: EXPLAIN ANALYZE 每条查询、distribution_key 对齐检查、PQE 执行检测
- Flink: Sink PK 对齐、列集匹配、connector 选型（VVR 11.6 必须 hologres connector）

### Phase 2: 交叉影响分析
- 新增/变更列 → API SELECT * 查询兼容性
- 视图变更 → 依赖该视图的 Flink/API 影响
- DK 变更 → 写入性能影响
- 新增索引 → INSERT/UPDATE 写入开销

### Phase 3: 输出
- SQL 优化审查报告: documents/reports/S-{N}-sql-optimization.md
- P0 问题 → 阻塞部署，打回修正
- P1/P2 问题 → 建议修复，记录 TODOLIST

### 输出格式
参考 [sql-optimizer角色规范](file:///D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md) 第五章

### 完成后通知
SendMessage(recipient="architect", content="SQL 优化审查完成，P0={count}，P1={count}")
`)
```

## 输入文档格式

### 支持的输入格式

#### TODOLIST 格式
```markdown
# N6.2-TODOLIST

## 任务概述
[任务描述]

## 技术要求
- 环境: [环境]
- 输入表: [表名]
- 输出表: [表名]

## 执行步骤
1. [步骤1]
2. [步骤2]

## 依赖项
- [依赖项]
```

#### 验证报告格式
```markdown
# N11-验证报告

## 阻塞问题
- [阻塞项1]
- [阻塞项2]

## 待修复
- [问题1]
- [问题2]
```

#### 改造方案格式
```markdown
# XXX-改造方案

## 现状问题
[问题描述]

## 改造方案
[方案描述]

## 预期效果
[效果]
```

## 生成规则

### 角色映射（v2.0 name 参数）

| 任务类型 | 推荐角色 | name 参数 |
|:---------|:---------|:----------|
| Flink 实时开发 | 实时工程师 | `realtime-engineer` |
| MaxCompute 离线 | 离线工程师 | `offline-engineer` |
| 数据采集 | 数据采集工程师 | `data-collector` |
| 数据质量/治理 | 数据治理工程师 | `data-governor` |
| 数据服务/报表 | 数据服务工程师 | `data-servicer` |
| BI 开发 | BI工程师 | `bi-engineer` |
| 需求/产品 | CEO | `ceo` |
| 架构/技术 | 架构师 | `architect` |
| 代码评审 | 代码评审者 | `reviewer` | ⚠️ P0: 必须 file:line + verbatim code, 未验证自动 suppress |
| 测试验证 | QA Lead | `qa-lead` |
| 发布部署 | 发布工程师 | `release-engineer` | ⚠️ P0: CreateNode/UpdateNode ✅ 允许, CreatePipelineRun PROD ❌ 禁止, 永不 retry |
| 文档撰写 | 技术文档工程师 | `technical-writer` | ⚠️ P0: /doc-generate (Diataxis) + /doc-sync |
| 复盘分析 | 复盘师 | `retro-engineer` | ⚠️ P0: Stale-Base Guard 4步预检, 过期 BLOCK |
| 钉钉推送 | 通知机器人 | `notification-bot` |
| **节点收纳** | **收纳工程师** | `{sprint}-organize` | 🆕 v3.0: 模板最后Phase, CreateWorkflowDefinition + UpdateNode 统一收纳 |
| **代码结构** | **代码架构师** | `code-architect` | 🆕 v3.5: CBM trace_path/search_graph/detect_changes 查询 |
| **SQL 优化** | **SQL 优化工程师** | `sql-optimizer` | 🆕 v3.2: 预部署 SQL 性能门禁, MC+Holo 双引擎 + 交叉影响分析。P0 阻塞部署。角色规范: [sql-optimizer角色规范](file:///D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md) |

## 部署边界规则（v3.2 · MANDATORY）

```
╔══════════════════════════════════════════════════════════════╗
║  CRITICAL: NEVER auto-execute PROD deployment               ║
║                                                            ║
║  PROD deployment MUST have an explicit human approval gate.  ║
║  模板中禁止嵌入 CreatePipelineRun / start-job 等 PROD 操作。  ║
║  违规视为 P0 事件，需立即回滚。                               ║
╚══════════════════════════════════════════════════════════════╝
```

> **核心**: Agent 可自动化创建/更新 DW 节点，但**禁止**发布到 PROD。

| 操作 | 自动化 | 说明 |
|:-----|:------:|:-----|
| `CreateWorkflowDefinition` | ✅ | 创建流程容器 |
| `CreateNode` | ✅ | 创建各类节点 (FLINK_SQL_STREAM/ODPS_SQL/DI 等) |
| `UpdateNode` | ✅ | 更新节点 SQL/配置 |
| `CreateResource` | ✅ | 上传 JAR/Python 等资源文件 |
| `CreateFunction` | ✅ | 注册 UDF |
| `CreatePipelineRun --Type Online` | ❌ | **必须用户批准** — 等于发布到 DEV/PROD |
| `ExecPipelineRunStage` | ❌ | 推进发布流水线，**必须用户操作** |
| VVP `create-deployment` | ❌ | VVP 部署需手动，签名问题 |
| VVP `start-job` | ❌ | 启动生产作业，**必须用户操作** |

### 模板中表达方式

```javascript
// ✅ 允许 — 创建节点
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## 创建 Flink SQL 节点
1. 使用 CreateNode 创建 FLINK_SQL_STREAM 节点
2. SQL 内容来自 s3_wip/n6_all_recommend.sql
### ⚠️ 不执行 CreatePipelineRun — 部署需用户批准
`)

// ❌ 禁止 — 在 Task prompt 中写 CreatePipelineRun
// 这些由用户手动操作
```

### 校验矩阵新增 (v3.2)

| 校验维度 | 检查 | 来源 |
|:---------|:-----|:-----|
| **部署边界** | 模板中是否包含 `CreatePipelineRun` / `start-job` → 警告移除 | MEMORY.md 上线铁律 |

### Skill 映射 (v2.6 更新)

| 任务需求 | 推荐 Skill (新) | 旧 Skill (已退役) |
|:---------|:----------------|:-----------------|
| DataWorks 链路巡检 | `dw-dw-status` | ~~`dataworks-data-ops`~~ |
| DataWorks 查日志 | `dw-dw-log` | ~~`dataworks-data-ops`~~ |
| DataWorks 重跑 | `dw-dw-rerun` | ~~`dataworks-data-ops`~~ |
| DataWorks 部署 | `dw-dw-deploy` | ~~`dataworks-datastudio-develop`~~ |
| DataWorks 改调度 | `dw-dw-update-cron` | ~~`dataworks-data-ops`~~ |
| DataWorks 建表 | `dw-create-table` | ~~`dataworks-datastudio-develop`~~ |
| DataWorks 建DI任务 | `dw-create-dijob` | ~~`dataworks-datastudio-develop`~~ |
| MaxCompute 查表结构 | `dw-mc-schema` | 🆕 新增 |
| MaxCompute 执行SQL | `dw-mc-run-sql` | 🆕 新增 |
| MaxCompute 数据质量 | `dw-mc-dq` | 🆕 新增 |
| **MaxCompute SQL 优化 (DDL/DML/DQL)** | **`Alibabacloud Odps Sql Generation`** | 🆕 v3.2: 分区裁剪/JOIN策略/窗口函数/生命周期/text2sql |
| **Hologres SQL 优化 (EXPLAIN/索引/DK)** | **`Hologres Query Optimizer`** | 🆕 v3.2: EXPLAIN ANALYZE/DK/CK/bitmap/PQE→HQE/GUC |
| 数据追溯排查 | `dw-trace-back` | 🆕 新增 (差异化能力) |
| **主数据管理** | **`dama-master-data`** | 🆕 DAMA Ch10: MDM四种架构/实体识别/代码映射 |
| **数据安全** | **`dama-data-security`** | 🆕 DAMA Ch7: L1-L4分类分级/脱敏策略/审计清单 |
| 影响面分析 | `dw-impact` | 🆕 新增 (差异化能力) |
| Hologres 执行计划 | `holo-explain` | 🆕 新增 |
| Hologres 慢查询 | `holo-slow-query` | 🆕 新增 |
| DataHub 订阅管理 | `hub-sub` | 🆕 新增 |
| DataHub Shard 管理 | `hub-shard` | 🆕 新增 |
| Flink 实例管理 | `alibabacloud-flink-instance-manage` | 📌 保留 (无替代) |
| DataWorks 元数据/API | `dataworks-open-api` | 📌 保留 (无替代) |
| 知识库写入/维护 | `Karpathy LLM Wiki` | 🆕 新增 |
| 知识库搜索/检索 | `Gbrain Multi-Agent Search` | 🆕 新增 |
| **代码结构查询** | **`codebase-memory-mcp` (trace_path/search_graph)** | 🆕 v3.5: CBM 14 tools, AST 知识图谱 |
| **代码变更影响** | **`codebase-memory-mcp` (detect_changes)** | 🆕 v3.5: Git diff → 爆炸半径 + 风险分级 |
| **跨系统关联** | **`mempalace_kg_query` (has_pitfall/has_documentation)** | 🆕 v3.5: CBM↔MemPalace KG 双向桥接 |
| 根因调试 | `gstack-openclaw-investigate` | — |
| 方案评审 | `gstack-openclaw-ceo-review` | — |
| 复盘总结 | `gstack-openclaw-retro` | — |

### 模板选择规则

| 场景 | 生成模板 |
|:-----|:---------|
| 仅有 TODOLIST | Teams 派发模板 |
| 有阻塞问题 | Investigation + 修复模板 |
| 新想法评估 | Office Hours 模板 |
| 技术方案评审 | CEO Review 模板 |
| 完整项目 | 组合工作流模板 |
| 涉及 SQL 变更（DDL/DML/DQL） | Teams + SQL 优化模板（组合） |
| 涉及代码变更 + SQL 变更 | Teams + 对抗式审查 + SQL 优化模板（组合） |
| DDL/表迁移/PROD部署 | Teams + **双Agent投票审查** + 对抗式审查 + SQL 优化模板 |
| 仅代码变更 | Teams + 对抗式审查模板 |
| 高风险DDL变更 | Teams + **双Agent投票审查** + 对抗式审查模板 |

## 任务编排策略：优先并行，按依赖串行

> **核心原则**：默认并行，仅在有明确依赖时串行。无依赖的任务绝不串行。

### 依赖关系识别规则

从 TODOLIST 或任务描述中识别以下依赖模式：

| 依赖模式 | 关键词 | 结论 |
|:---------|:-------|:-----|
| A 需要等 B 完成 | "依赖X"、"等X完成后"、"基于X" | A → B（串行） |
| A 和 B 独立 | "并行"、"同时"、"独立"、"分别" | A ∥ B（并行） |
| C 需要 A 和 B 都完成 | "等A和B都完成后"、"基于A、B" | C → A∥B（串行） |
| A/B/C 完全独立 | 无依赖关键词 | A ∥ B ∥ C（全并行） |

### 编排决策流程

```
分析任务列表
    │
    ├── 有依赖链？ ──是──→ 按依赖顺序分组
    │                      ├── 组内：串行
    │                      └── 组间：并行
    │
    └── 无依赖链？ ──是──→ 全部并行派发
```

### 模板表达方式

#### 独立任务 → 并行派发

```javascript
// ========== 独立任务 → 并行派发 ==========
// 三个任务完全独立，同时执行
Task(name="realtime-engineer-1", team_name="gstack-team", prompt=`部署 n6_ads_tag_recommend...`)
Task(name="realtime-engineer-2", team_name="gstack-team", prompt=`部署 n6_ads_region_recommend...`)
Task(name="realtime-engineer-3", team_name="gstack-team", prompt=`部署 n6_ads_sys_recommend...`)
// 以上三个 Task 同时执行，不需要等待
```

#### 有依赖 → 串行派发

```javascript
// ========== 有依赖 → 串行派发 ==========
// Step 1: 并行开发
Task(name="realtime-engineer-1", team_name="gstack-team", prompt=`开发 Tag 推荐 Job...`)
Task(name="realtime-engineer-2", team_name="gstack-team", prompt=`开发 Region 推荐 Job...`)
// Step 1 的两个任务并行执行

// Step 2: 等待 Step 1 完成后执行
Task(name="realtime-engineer", team_name="gstack-team", prompt=`合并 Tag + Region 推荐结果...`)
// Step 2 必须等待 Step 1 完成
```

#### 复杂依赖示例

#### 双Agent投票审查模式 (v3.7)

```javascript
// ========== 高风险DDL变更 — 双Agent投票 ==========
// 两个 reviewer 并行独立审查同一DDL
Task(name="reviewer-1", team_name="gstack-team", prompt=`
## DDL审查 (独立视角1)
### 审查内容: [DDL语句]
### 审查维度: 分区/索引/DK/CK/列类型/生命周期
### 输出格式: {safe: true/false, concerns: [...], score: 1-10}
`)

Task(name="reviewer-2", team_name="gstack-team", prompt=`
## DDL审查 (独立视角2)
### 审查内容: [DDL语句] 
### 审查维度: 分区/索引/DK/CK/列类型/生命周期
### 输出格式: {safe: true/false, concerns: [...], score: 1-10}
`)

// architect 对比分歧
Task(name="architect", team_name="gstack-team", prompt=`
## 投票仲裁
- 双一致通过 -> 部署
- 一分歧 -> 展示差异, 人工裁决
- 双否决 -> 打回修正
`)
```


```javascript
// ========== 复杂依赖示例 ==========
// Phase 1: 并行（A ∥ B ∥ C）
Task(name="data-collector", team_name="gstack-team", prompt=`配置 DataHub Topic...`)
Task(name="realtime-engineer-1", team_name="gstack-team", prompt=`开发 Tag 推荐 Job...`)
Task(name="realtime-engineer-2", team_name="gstack-team", prompt=`开发 Region 推荐 Job...`)

// Phase 2: 等 Phase 1 全部完成（D → A∥B∥C）
Task(name="realtime-engineer", team_name="gstack-team", prompt=`开发 Merge Job，整合 A + B + C 结果...`)

// Phase 3: 并行（E ∥ F，基于 Phase 2）
Task(name="data-governor", team_name="gstack-team", prompt=`验证 ADS 表数据...`)
Task(name="data-governor", team_name="gstack-team", prompt=`验证 DataHub Topic 数据...`)
// E 和 F 可并行，都依赖 Phase 2 完成

// Phase 4: 串行（G → E∥F）
Task(name="realtime-engineer", team_name="gstack-team", prompt=`端到端延迟测试...`)
// G 必须等 E 和 F 都完成
```

### 依赖关系标注规范

在生成的任务模板中，**必须**用注释明确标注依赖关系：

```javascript
// ========== N6 验证部署 ==========
// 依赖关系：
//   Phase 1（并行）: T1.1 ∥ T1.2 ∥ T1.3
//   Phase 2（等 Phase 1）: T2.1
//   Phase 3（并行，等 T2.1）: T3.1 ∥ T3.2
//   Phase 4（等 T3.1 ∥ T3.2）: T4.1

// Phase 1: 并行部署三个 Job
Task(name="realtime-engineer-1", team_name="gstack-team", prompt=`部署 Tag Job...`)
Task(name="realtime-engineer-2", team_name="gstack-team", prompt=`部署 Region Job...`)
Task(name="realtime-engineer-3", team_name="gstack-team", prompt=`部署 Sys Job...`)

// Phase 2: 等待 Phase 1 完成后验证
Task(name="data-governor", team_name="gstack-team", prompt=`ADS 表数据验证...`)
```



### 冲突检测规则 (v3.8)

生成并行任务模板时，自动检查 CBM 实体冲突：
- 两个 Task 涉及同一文件路径 -> 标注「⚠️ 潜在冲突，建议串行」
- 涉及同一 CBM high-priority 函数 -> 强制串行 + 标注「冲突实体: {函数名}」
- 冲突检测结果嵌入模板顶部的「依赖关系」注释块

冲突策略见 MEMORY.md「多Agent并行冲突策略 (2026-07-03)」
### 常见反模式（避免）

| 反模式 | 问题 | 正确做法 |
|:-------|:-----|:---------|
| "按顺序执行 Step 1 → 2 → 3" | 无依赖时串行，浪费时间 | 独立任务并行 |
| "等所有任务完成后再..." | 人为制造阻塞 | 按依赖分组 |
| "先跑 A 再跑 B"（无依赖） | 不必要的串行 | A ∥ B 并行 |

### 依赖标注消费

gstack 模板中的依赖标注（`// A → B`、`// A ∥ B`、`// Phase 1（并行）`）可被 **superpowers-dispatching-parallel** 直接消费，无需重新分析依赖。dispatching-parallel 识别到已有依赖图后，跳过 Phase 1（依赖分析），直接进入 Phase 2（批次分组派发）。

```
gstack 模板                       dispatching-parallel
    │                                    │
    ├── // Phase 1: A ∥ B ∥ C           │
    ├── Task(A)                          │
    ├── Task(B)                  ──→     读取依赖标注 → 跳过分析 → 直接派发
    ├── Task(C)                          │
    └── // Phase 2: D → A∥B∥C           │
```

## 生成前校验阶段（v2.7 新增 · MANDATORY）

> **核心原则**: 在生成 Task 模板之前，必须先用 LLM Wiki 和 Gbrain 对输入文档做交叉校验，确保不犯已知错误、不违背架构决策。

### 校验流程.

```
收到"生成模板"指令
    │
    ├── Step 1: 读 LLM Wiki 索引
    │   Read(~/.workbuddy/wiki-knowledge/wiki/index.md)
    │   → 获取: 架构决策 / 踩坑 / 规范 / Skill 映射
    │
    ├── Step 2: Gbrain 语义搜索关联内容
    │   gbrain query "[任务主题关键词]" --limit 3
    │   → 获取: 相关历史分析 / 类似任务的解决方案
    │
    ├── Step 3: 交叉校验
    │   逐条检查 (7 维):
    │   ✅ Skill 映射是否正确 (新 dw-* vs 旧 dataworks-*)
    │   ✅ 权重/参数是否与 V1 需求一致 (已发现偏差则告警)
    │   ✅ 是否违背已知架构决策 (如: NOT EXISTS 不可用)
    │   ✅ 表名/字段是否与 MySQL 真实库表一致
    │   ✅ 表命名是否符合 OneData 规范 (ODS/DWD/DWS/ADS 分层)
    │   ✅ 建表语句是否声明粒度、是否违反事实/维度设计原则
    │   ✅ CBM detect_changes: 代码变更是否触发已知踩坑 (has_pitfall) 或关联文档 (has_documentation)
    │
    ├── Step 4: 偏差告警
    │   如发现不一致 → 在生成的模板顶部加入警告块
    │
    └── Step 5: 生成最终模板
```

### 校验矩阵 (v3.5 扩展为 11 维).

| 校验维度 | 数据来源 | 检查方式 | 示例 |
|:---------|:---------|:---------|:------|
| **Skill 选型** | LLM Wiki `eng-skill-arch` | 检查是否用了旧 Skill | ❌ `dataworks-data-ops` → ✅ `dw-dw-status` |
| **权重/参数** | LLM Wiki `MEMORY.md` P0 偏差表 | 检查生成的参数是否与 V1 需求一致 | ❌ `COLLECT=4.0` → ✅ `COLLECT=1.0` |
| **架构约束** | LLM Wiki `std-flink-sql` | 检查是否违反已知限制 | ❌ `NOT EXISTS` → ✅ `INSERT_OR_UPDATE` |
| **数据源正确性** | Gbrain `query "表名 字段"` | 检查引用的表/字段是否真实存在 | ❌ `t_user_behavior` → ✅ `DataHub user_behavior_topic` |
| **数据治理规范** | alibaba-data-governance M1-M6 | 检查表命名/分层/粒度 | 例: ods_* 放错层 |
| **历史踩坑** | Gbrain `search "踩坑 错误信息"` | 检查是否有已知问题 | ⚠️ 发现 `TIMESTAMPTZ` 踩坑 → 改为 `TIMESTAMP_LTZ(3)` |
| **DI 安全规则 (v2.9)** | alibaba-data-governance M7 | ⛔ 禁止 `column:["*"]`，DI 同步必须显式列名同名映射 | ❌ `"*"` → ✅ `["id","name",...]` 两端同名同序 |
| **Flink SQL 资源引用 (v3.1)** | MEMORY.md | ⛔ `@resource_reference` **每行一个**，禁止 `{"a.jar","b.jar"}` 合并写法 | ❌ `--@resource_reference{"a.jar","b.jar"}` → ✅ 分两行各写一个 |
| **Flink SQL Connector (v3.1)** | MEMORY.md | ⛔ VVR 11.6 JDBC Connector 不支持 `sink.on-conflict-action`，写 Hologres 必须用 `connector='hologres'` | ❌ `connector='jdbc'` + `sink.on-conflict-action` → ✅ `connector='hologres'` + `endpoint/dbname/tablename` |
| **代码影响面 (v3.5)** | CBM detect_changes + MemPalace KG | ⛔ 修改的代码是否关联已知踩坑(has_pitfall)和架构文档(has_documentation)。CBM 实体在 KG 中有 has_pitfall→联动 LLMWiki pit 页面预警 |
| **SQL 性能预检 (v3.2)** | sql-optimizer角色规范 | ⛔ 预部署 SQL 优化门禁：MC分区裁剪/JOIN策略/全表扫描，Holo EXPLAIN/DK对齐/PQE检测/API LIMIT，Flink Sink PK/列集/connector，交叉影响分析 | ❌ 无 EXPLAIN → ✅ EXPLAIN ANALYZE 审查；❌ 无 DK → ✅ 按 JOIN/GROUP BY 键设 DK；❌ PQE → ✅ HQE 改写 |
| **知识去重 (v3.3)** | GBrain semantic search | 创建 pit- 前语义搜索已有页面，score > 0.8 → 聚合而非新建，详见 [LinkAiDetect](file:///D:/gstack_tems/gstack_worktree/docs/LinkAiDetect.md) | ❌ 重复 pit → ✅ 追加 [CONFIRMED] |

### 偏差告警格式.

生成 Task 模板时，若校验发现偏差，在模板顶部插入:

```markdown
⚠️ 生成前校验告警:
- [LLM Wiki] 权重 COLLECT=4.0 与 V1 需求 COLLECT=1.0 不一致 → 已自动修正
- [Gbrain] 搜索到 sys V2 历史踩坑: NOT EXISTS 不支持 → SQL 已改用 INSERT_OR_UPDATE
- [LLM Wiki] Skill 引用 dataworks-data-ops 已废弃 → 已替换为 dw-dw-status
```

---

---

## SQL 优化预检阶段（v3.2 新增 · MANDATORY）.

> **核心原则**: 任何涉及 SQL 变更（DDL/DML/DQL）的任务，必须在部署前经过 sql-optimizer 审查。从全局宏观视角（MaxCompute + Hologres + Flink 交叉分析）杜绝"上线后变慢再救火"。

### 为什么需要 SQL 优化预检.

| 反模式 (v3.1) | 问题 | v3.2 正确做法 |
|:--------------|:-----|:--------------|
| API SQL 写完直接上线 | 查询变慢，用户体验差，被动救火 | 预部署 EXPLAIN ANALYZE + DK/索引审查 |
| 视图层层嵌套不审查 | 查询计划爆炸，Holo 资源打满 | 视图展开 + 索引策略审查 |
| Flink Sink 表结构随意 | 写放大、PK 冲突、行膨胀 | Schema + DK + connector 审查 |
| MaxCompute 全表扫描 | 费用飙升、调度超时 | 分区裁剪 + JOIN 策略审查 |
| 发现问题后被动救火 | 线上故障、回滚、加班 | 前置优化门禁，正向反馈到 TODOLIST |

### SQL 优化预检流程.

```
开发完成（realtime/offline/data-servicer）
    │
    ├── Step 1: 自动检测 SQL 变更类型
    │   涉及 DDL？ → MC 建表优化 / Holo DK+CK+索引
    │   涉及 DML？ → MC 写入策略 / Holo INSERT_OR_UPDATE
    │   涉及 DQL？ → MC 分区裁剪 / Holo EXPLAIN ANALYZE
    │   涉及 Flink Sink？ → PK/列集/connector 审查
    │
    ├── Step 2: 判断是否需要 sql-optimizer
    │   有 SQL 变更？ → 是 → 自动插入 sql-optimizer Task
    │   纯配置/文档变更？ → 否 → 跳过
    │
    ├── Step 3: sql-optimizer 审查（与 reviewer 并行）
    │   Task(name="sql-optimizer", ...)
    │   ├── 加载 Alibabacloud Odps Sql Generation (MC)
    │   ├── 加载 Hologres Query Optimizer (Holo)
    │   ├── Phase 1: 单引擎优化
    │   ├── Phase 2: 交叉影响分析
    │   └── Phase 3: 输出优化报告
    │
    └── Step 4: 门禁判定
        P0 = 0？ → 🟢 通过 → 可部署
        P0 > 0？ → 🔴 打回 → 修正后重审
```

### SQL 优化检查清单.

| # | 引擎 | 检查项 | P-Level |
|:--|:-----|:------|:--------|
| 1 | MC | 分区裁剪（所有查询带分区条件） | P0 |
| 2 | MC | JOIN 策略（大表 JOIN 小表用 MAPJOIN） | P0 |
| 3 | MC | 全表扫描（禁止 SELECT * FROM 大表无 WHERE） | P0 |
| 4 | MC | 列裁剪（只 SELECT 需要的列） | P1 |
| 5 | MC | 生命周期（ODS≤30d, DWD≤90d, ADS≤180d） | P1 |
| 6 | Holo | distribution_key（与 JOIN/GROUP BY 键对齐） | P0 |
| 7 | Holo | clustering_key（范围查询列设 CK） | P0 |
| 8 | Holo | PQE 执行（禁止 ExecuteExternalSQL） | P0 |
| 9 | Holo | API 查询 LIMIT（所有 API 查询必加 LIMIT） | P0 |
| 10 | Holo | 统计信息（表有 ANALYZE 过） | P1 |
| 11 | Flink | Sink PK 对齐（Flink PK = Holo 物理 PK） | P0 |
| 12 | Flink | Sink 列集匹配（Flink INSERT 列 = Holo 物理列） | P0 |
| 13 | Flink | connector 选型（VVR 11.6 必须 hologres connector） | P0 |
| 14 | 交叉 | 新增列 → API SELECT * 兼容性 | P0 |
| 15 | 交叉 | 视图变更 → 下游 Flink/API 影响 | P0 |

### 反模式.

| 反模式 | 问题 | 正确做法 |
|:-------|:-----|:---------|
| 上线后才审查 SQL | 被动救火 | 预部署门禁 |
| 只看单表不看全局 | 优化了 A 表搞垮了 B 查询 | 交叉影响分析 |
| EXPLAIN 不看直接上线 | 执行计划爆炸 | 每条 SQL 必 EXPLAIN |
| Holo 不设 DK 就用 | 数据全量 shuffle | 按 JOIN/GROUP BY 键设 DK |
| API 查询无 LIMIT | 全表返回打满网络 | 强制 LIMIT + 分页 |

---

## 节点收纳规划阶段（v3.0 新增 · MANDATORY）.

> **核心原则**: 创建任何 DataWorks 节点前，必须先设计 workflow 树形结构。杜绝"先创建后收纳"的反模式。

### 为什么需要收纳规划.

| 反模式 (v2.x) | 问题 | v3.0 正确做法 |
|:--------------|:-----|:--------------|
| 每个 agent 各自创建节点，路径散落 | 用户无法一眼看清哪些节点属于哪个项目 | 模板开头先画 workflow 树 |
| 创建完成后才开一个新 agent 去收纳 | 额外耗时 + 容易遗漏节点 | 每个 agent 创建节点时指定 ContainerId |
| workflow 命名无规范 | s1_dim_daily / s1_data_ingestion 混乱 | 统一 `{sprint}_{layer}` 命名 |

### 收纳规划流程.

```
分析 TODOLIST 任务列表
    │
    ├── Step 1: 识别节点类型
    │   DI 同步节点 → {sprint}_di_sync
    │   ODPS_SQL 节点 → {sprint}_dim_build / {sprint}_dwd_build
    │   Flink 节点 → 沿用已有 workflow
    │
    ├── Step 2: 设计 workflow 树
    │   Business_flow/manual_sync_workflow/
    │   ├── {sprint}_di_sync/         ← 所有 DI 节点
    │   ├── {sprint}_dim_build/       ← 所有 DIM 构建节点
    │   └── {sprint}_validation/      ← 数据校验/质量节点
    │
    ├── Step 3: 生成收纳规划图
    │   在模板顶部输出 D2 diagram + 树形文本
    │
    ├── Step 4: 模板中嵌入 workflow 创建指令
    │   每个 Phase 的 Task 包含 ContainerId 参数
    │
    └── Step 5: 最后 Phase 统一收纳验证
        独立 Task 负责 CreateWorkflowDefinition + UpdateNode 移动
```

### 收纳规划输出格式.

每个生成的模板 **必须** 在头部输出以下内容:

```markdown
## DataWorks 节点收纳规划.

### Workflow 树.

Business_flow/manual_sync_workflow/
├── {sprint}_di_sync/                 ← DI 同步节点 (N 个)
│   ├── n9_di_area_sync
│   ├── n9_di_information_count_sync
│   └── ...
├── {sprint}_dim_build/               ← DIM 构建节点 (N 个)
│   ├── n9_dwd_dim_area
│   ├── n9_dwd_dim_weight_dict
│   └── ...
└── {sprint}_validation/              ← 数据校验节点 (N 个)
    └── n9_dq_s1_validation

### 依赖关系.

```d2
direction: right
project_root -> DI: DI Sync Workflow
DI -> DIM: DIM Build Workflow
DIM -> VAL: Validation Workflow
```

### 收纳指令.

Task(name="{sprint}-organize", team_name="gstack-team", prompt=`
## 节点收纳任务

### 1. 创建工作流
使用 CreateWorkflowDefinition API 创建上述 3 个 workflow, 路径:
- Business_flow/manual_sync_workflow/{sprint}_di_sync/
- Business_flow/manual_sync_workflow/{sprint}_dim_build/
- Business_flow/manual_sync_workflow/{sprint}_validation/

### 2. 移动节点
使用 UpdateNode API 将所有节点移入对应 workflow (设置 metadata.container.uuid)

### 3. 验证
ListNodes 确认所有节点路径正确
`)
```

### 收纳检查清单.

生成模板前必须确认:

| # | 检查项 | 状态 |
|:-:|:-------|:----:|
| 1 | 所有 DI 节点归属同一 workflow | ⬜ |
| 2 | 所有 DIM/DWD 节点归属同一 workflow | ⬜ |
| 3 | workflow 路径遵循 `Business_flow/manual_sync_workflow/` 根路径 | ⬜ |
| 4 | 命名规范: `{sprint}_{layer}` (如 s1_di_sync, s1_dim_build) | ⬜ |
| 5 | 模板中包含 CreateWorkflowDefinition + UpdateNode 收纳指令 | ⬜ |
| 6 | 依赖关系在 D2 图中清晰标注 | ⬜ |

### 反模式.

| 反模式 | 问题 | 正确做法 |
|:-------|:-----|:---------|
| 先创建节点，事后收纳 | 节点散落，额外耗时 | 模板阶段就设计好 workflow |
| 每个 agent 自定路径 | 路径不一致 | 模板统一指定 ContainerId |
| 收纳只做一次 | 新节点又散落 | 每个 Phase 的 Task 都指定 ContainerId |
| DI 和 DIM 混在一个 workflow | 调度粒度粗 | 按节点类型分 workflow

## 示例

### 示例1：从 TODOLIST 生成（v2.0）

**输入**：
```
生成 GStack 任务模板：[N6.2-TODOLIST](file:///d:/real_time_recommendation_space/documents/N6.2-TODOLIST.md)
```

**输出**（聊天框模板）：
```javascript
// ========== N6.2 Flink 实时任务开发 ==========
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## 任务：N6.2 三维度推荐 Flink Job 开发

### Skill 参考
aliyun-realtime:
- 创建 Flink 作业：DataWorks Flink SQL 节点开发
- 开发源表/结果表/维表 JOIN
- 配置窗口聚合和实时写入 Hologres

aliyun-offline:
- 创建 MaxCompute 表：ods_upward_*, dwd_upward_*, dws_upward_*
- 开发 DWD → DWS ETL SQL
- 配置 DataWorks 调度

aliyun-datacollector:
- 配置 SLS 日志采集
- 配置 DATAHUB Topic
- CDC/Binlog 采集

### 具体任务
1. 开发 Tag 推荐 Flink Job
2. 开发 Region 推荐 Flink Job
3. 开发 Sys 推荐 Flink Job
4. 配置数据质量规则
5. 部署到开发环境验证

### 输出要求
- Flink SQL 代码提交
- DEV 环境部署验证
- 通知 data-governor 进行数据质量评审
`)

// ========== 完成后通知（使用 SendMessage） ==========
SendMessage(
  type="message",
  recipient="data-governor",
  content="N6.2 Flink Job 开发完成，申请数据质量评审",
  summary="N6.2 开发完成"
)
```

**自动保存**：同时在 [N6.2-TODOLIST-template.md](file:///d:/real_time_recommendation_space/gstack-templates/N6.2-TODOLIST-template.md) 生成 MD 文件

### 示例2：从验证报告生成（v2.0）

**输入**：
```
生成 GStack 任务模板：[N11-验证报告](file:///d:/real_time_recommendation_space/documents/N11-验证报告.md)
```

**输出**（聊天框模板）：
```javascript
// ========== Bug 调查任务 ==========
Task(name="reviewer", team_name="gstack-team", prompt=`
## 任务：Flink UDF 报错调查 [P0]

### 问题描述
Flink Job 启动失败
错误：java.lang.ClassNotFoundException: com.upward.udf.WeightCalculator

### 调查维度
1. JAR 包是否正确上传到 OSS
2. 函数是否在 DataWorks 注册
3. Flink Job 配置是否正确

### Skill参考
gstack-openclaw-investigate

### 输出格式
{
  "根因": "具体原因",
  "证据": ["证据1", "证据2"],
  "修复建议": "..."
}
`)

// ========== 修复任务（根据调查结果） ==========
// 调查结果出来后，派发修复任务
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## 任务：修复 Flink UDF 问题

### 根因
（来自 reviewer 的调查结果）

### 修复步骤
1. 重新上传 UDF JAR 到 OSS
2. 在 DataWorks 注册函数
3. 重启 Flink Job
4. 验证数据输出

### Skill参考
aliyun-realtime
aliyun-offline

### 输出要求
- 修复完成
- Job 正常运行
- 通知 qa-lead 进行回归测试
`)
```

### 示例3：组合工作流（v3.2 升级版）

**输入**：
```
使用 GStack 组合工作流：
- 评估 N6.2 + N6.3 模块
- 技术栈：Flink + Hologres
- 团队：2人
```

**输出**（聊天框模板）：
```javascript
// ========== GStack 组合工作流 ==========

// Step 1: Office Hours 评估
@gstack-openclaw-office-hours
评估是否启动 N6.2 和 N6.3 模块：
- N6.2：三维度推荐 Flink Job
- N6.3：推荐池写入 Job
技术栈：Flink + Hologres
团队：2人，工期：约2周

// Step 2: CEO Review 评审（假设 Step 1 通过）
@gstack-openclaw-ceo-review
评审 N6.2 + N6.3 技术方案：
- Flink Job 的性能设计
- Hologres 写入策略
- 与 N5 模块的集成
请从可行性、风险、成本角度评审。

// Step 3: Teams 派发（假设 Step 2 通过）
Task(name="realtime-engineer", team_name="gstack-team", prompt=`
## N6.2 开发任务

### Skill 参考
aliyun-realtime
aliyun-offline

### 具体任务
[从需求生成]

### 输出要求
- Flink SQL 代码
- DEV 部署验证
`)

Task(name="offline-engineer", team_name="gstack-team", prompt=`
## N6.3 开发任务

### Skill 参考
aliyun-offline

### 具体任务
[从需求生成]

### 输出要求
- MaxCompute SQL 代码
- 调度配置
`)

// Step 4: SQL 优化门禁（v3.2 新增，与 reviewer 并行）
Task(name="sql-optimizer", team_name="gstack-team", prompt=`
## SQL 预部署优化审查

### Skill 参考
Alibabacloud Odps Sql Generation (MaxCompute DDL/DML/DQL)
Hologres Query Optimizer (EXPLAIN ANALYZE/DK/CK/索引)

### 审查范围
- N6.2 Flink Sink 表 DDL（Hologres）
- N6.3 MaxCompute DWD → ADS ETL SQL
- API 查询 SQL（如有新增）

### Phase 1: 单引擎优化
- MaxCompute: 分区裁剪、JOIN 策略
- Hologres: EXPLAIN ANALYZE、DK 对齐、PQE 检测

### Phase 2: 交叉影响分析
- Flink Sink 列集变更 → Holo API 查询兼容性
- MaxCompute 表结构 → 下游依赖影响

### P0 阻塞 → 打回修正; P1/P2 → 记录 TODOLIST
`)

// Step 4.5: 对抗式审查（与 reviewer + sql-optimizer 并行）
Task(name="qa-lead", team_name="gstack-team", prompt=`
## 对抗式审查

### 审查模式
假设你是恶意用户/极端边界情况，主动寻找：
- 空值/超大值/未来时间/特殊字符输入 -> 是否崩溃或产生脏数据
- 死循环/内存泄漏/重试风暴 -> 资源耗尽风险
- 时区/编码/并发 -> 数据正确性

### 执行方式
多Agent并发审查 (dispatching-parallel), 每发现一个漏洞生成一条 P-Level 记录
`)

// Step 5: 完成后复盘
Task(name="retro-engineer", team_name="gstack-team", prompt=`
## N6.2 + N6.3 复盘任务

### 复盘维度
1. 需求交付：完成率、交付周期
2. 代码质量：评审覆盖率、Bug密度
3. SQL 性能：优化前后对比、门禁通过率
4. 发布效率：发布成功率

### 数据来源
- reviewer：代码评审数据
- sql-optimizer：SQL 优化审查报告
- qa-lead：测试报告
- release-engineer：发布记录
`)
```

## 模板保存规则

### 保存位置
```
{当前工作空间}/gstack-templates/
```

例如当前工作空间是 `d:/real_time_recommendation_space`，则模板保存到：
[d:/real_time_recommendation_space/gstack-templates/](file:///d:/real_time_recommendation_space/gstack-templates/)

### 文件命名规则

| 输入类型 | 保存文件名 |
|:---------|:-----------|
| 单个 TODOLIST | `{源文件名}-template.md` |
| 验证报告 | `{源文件名}-template.md` |
| 阻塞问题 | `{源文件名}-template.md` |
| 组合工作流 | `{任务名}-组合工作流-template.md` |

### 文件夹结构示例
```
gstack-templates/
├── [N6.2-TODOLIST-template.md](file:///d:/real_time_recommendation_space/gstack-templates/N6.2-TODOLIST-template.md)
├── [N6.3-TODOLIST-template.md](file:///d:/real_time_recommendation_space/gstack-templates/N6.3-TODOLIST-template.md)
├── [N11-验证报告-template.md](file:///d:/real_time_recommendation_space/gstack-templates/N11-验证报告-template.md)
└── [N6.2-N6.3-组合工作流-template.md](file:///d:/real_time_recommendation_space/gstack-templates/N6.2-N6.3-组合工作流-template.md)
```

---

## 阻塞处理规约：手动操作手册生成（MANDATORY）

> **核心原则**：当任务遇阻塞且原因是**控制台/UI手动操作**时，不得仅抛错误码。必须：
> 1. 先查找并引用官方帮助文档
> 2. 生成详细的MD操作手册
> 3. 指引用户逐步操作

### 触发条件

以下情况**必须**生成手动操作手册：

| 阻塞类型 | 示例 | 说明 |
|:---------|:-----|:------|
| 资源配额/配置项 | DataService CU配额、资源组配置、RAM权限 | 只能在控制台修改，无API |
| 产品功能开关 | 白名单、公测开通、功能首次启用 | 需用户手动开启 |
| 网络/安全配置 | VPC绑定、白名单IP、安全组规则 | 需控制台操作 |
| 计费/订购 | 包年包月续费、按量付费开通 | 需用户购买 |
| 第三方服务 | SLS服务开通、友盟采购 | 需走采购流程 |

### 生成流程

```
遇到阻塞
    │
    ├── 是API可解？ ──是──→ 尝试API/CLI自动化解决
    │
    └── 需手动操作？ ──是──→ 执行以下3步：
        1. 搜索官方文档：WebSearch("aliyun 产品名 功能名 配置文档")
        2. 提取关键参数：记录页面路径、按钮位置、参数名
        3. 生成MD手册：使用「模板3：手动操作手册模板」
             ├── 引用官方文档URL
             ├── 填充前置条件（RAM权限、登录等）
             ├── 逐步操作截图指引
             ├── 填写环境特定参数（资源组ID、工作空间ID等）
             └── 包含验证方法和后续任务
```

### 手册保存规则

| 场景 | 保存位置 | 命名规则 |
|:-----|:---------|:---------|
| 项目内阻塞 | `{项目路径}/tracking/` | `{任务名}_手动操作手册.md` |
| 全局通用阻塞 | `gstack-templates/` | `{产品名}_{功能}_操作手册.md` |

### 手册内容必须包含

| 要素 | 必须 | 说明 |
|:-----|:----:|:------|
| 建议先阅读官方文档 | ✅ | 位于官方文档链接下方 |
| 前置条件检查清单 | ✅ | `[ ] ` 格式的可勾选清单 |
| 逐步操作步骤 | ✅ | Step 1/2/3 编号，含按钮名称 |
| 环境特定参数 | ✅ | 替换为实际资源组ID、工作空间ID等 |
| 验证方法 | ✅ | 命令行或控制台查询 |
| 阻塞解除后的后续任务 | ✅ | 完成后通知谁、恢复哪些任务 |
| 常见问题 | ✅ | 常见报错及排查方法 |

### 反模式（避免）

| 反模式 | 问题 | 正确做法 |
|:-------|:-----|:---------|
| 只抛错误码 "XXX错误" | 用户不知如何操作 | 生成手册+引用官方文档 |
| 说"请手动配置"但无步骤 | 用户需要猜测操作路径 | Step 1/2/3 逐步指引 |
| 复制粘贴官方文档 | 太长且与环境无关 | 提炼关键参数+填充环境信息 |
| 没有验证方法 | 用户不知道操作是否正确 | 提供验证命令+预期结果 |

---

## 任务完成必做规范（v2.7 · MANDATORY）

> **核心原则**: 每个 Task 完成后，必须执行以下 6 项收尾工作，不得跳过。

### 八项必做（v3.5 升级）

| # | 必须项 | 说明 | 模板表达 |
|:--|:------|:-----|:---------|
| 1 | **写验证报告** | 每个任务完成后生成验证报告 MD 文件 | 存 `documents/reports/S-{N}-验证报告.md` |
| 2 | **更新 TODOLIST 状态** | 将对应任务 ⬜ → ✅ | 编辑 TODOLIST.md 状态列 |
| 3 | **保存 SQL/DDL 文件** | 代码文件存放到规范的本地路径 | 存 `dataworks_nodes/{module}/sqls/S-{N}_{name}.sql` |
| 4 | **跳转链接关联** | MD 文档 + SQL 文件在 TODOLIST 中加跳转链接 | TODOLIST 行加 `[报告](reports/...) \| [SQL](../../dataworks_nodes/...)` |
| 5 | **更新 LLM Wiki** | 将关键经验/决策/踩坑写入通用知识库 | `~/.workbuddy/wiki-knowledge/wiki/` 新增或更新页面 + 更新 index.md |
| 6 | **同步 Gbrain** | 🔌 v3.4: PostToolUse Hook 已自动 sync+embed。Agent 仅需 stats 验证。 | `cd ~/gbrain && bun run src/cli.ts stats` (验证 pages/chunks 已更新) |
| 7 | **SQL 优化沉淀 (v3.2)** | sql-optimizer 审查通过后，将优化案例写入 LLM Wiki pit- 页面 | 存 `~/.workbuddy/wiki-knowledge/wiki/pit-sql-{slug}.md` |
| 8 | **验证 CBM 索引同步 (v3.5)** |
| 9 | **对抗式审查 (v3.6)** | 代码变更后执行多Agent对抗式审查 (qa-lead, dispatching-parallel) → 报告边界漏洞 + 极端输入风险 | 代码变更后确认 CBM 已重索引 + MemPalace KG bridge 已更新 (🔌 PostToolUse Hook 自动处理 git commit) | `cbm cli index_status` + `python scripts/hooks/cbm_kg_bridge.py --incremental` |

### 模板生成时嵌入

生成 Task 模板时，**每个 Task 的输出要求**必须包含这四项：

```
### 输出要求
- ✅ [任务自身的验收检查]
- ✅ [验证方法]
- 📝 **写验证报告**: `documents/reports/S-{N}-验证报告.md`
- 📋 **更新 TODOLIST**: `{TODOLIST文件名}` 中 S-{N} ⬜ → ✅
- 📂 **SQL 文件**: `dataworks_nodes/{module}/sqls/S-{N}_{文件名}.sql`（有 SQL/DDL 时）
- 🔗 **跳转链接**: TODOLIST S-{N} 行加 `[报告](reports/S-{N}-验证报告.md) | [SQL](../../dataworks_nodes/...)`
- 📚 **更新 LLM Wiki**: 在 `~/.workbuddy/wiki-knowledge/wiki/` 新增/更新页面, 更新 index.md
- 🔍 **同步 Gbrain** (🔌 Hook 已自动处理): PostToolUse Hook 在 Wiki 文件变更后自动 sync+embed。Agent 仅需验证: `cd ~/gbrain && bun run src/cli.ts stats`
- 🏎️ **SQL 优化审查** (有 SQL 变更时): sql-optimizer 审查 + 报告 `documents/reports/S-{N}-sql-optimization.md`
```

### 反模式

| 反模式 | 问题 | 正确做法 |
|:-------|:-----|:---------|
| 完成就完成了，不写报告 | 后续追溯困难 | 每个任务生成验证报告 |
| 改了代码不更新 TODOLIST | 进度追踪断裂 | 做完即更新状态 |
| SQL 写在聊天里不保存文件 | 丢失可复现性 | 保存到规范路径 + 跳转链接 |

---

## ⛔ 模板生成强制收尾规则（v3.3 · MANDATORY · NO EXCEPTIONS）

> **此规则优先级最高。任何生成的任务模板，必须在文件末尾自动嵌入以下内容，不得遗漏。**

### 嵌入格式（直接追加到模板文件末尾）

```markdown
---

## ⚠️ 模板使用铁律（生成器自动追加 · v3.3）

> **使用此模板执行任务时，每完成一个 Task，必须立即执行以下操作：**

### 📋 每个 Task 完成后必做
1. **更新 TODOLIST 状态**: 将对应任务 `⬜` → `✅`，编辑对应的 TODOLIST.md
2. **文件跳转关联**: 在 TODOLIST 中加跳转链接:
   - `[报告](reports/S-{N}-验证报告.md)` — 验证报告
   - `[脚本](../../scripts/hooks/{name})` — 生成的脚本文件
3. **写验证报告**: 存 `documents/reports/S-{N}-验证报告.md`
4. **更新 LLM Wiki** (重大决策/踩坑): `~/.workbuddy/wiki-knowledge/wiki/` → 更新 index.md

### 🔗 本模板产生的文件索引
| 任务 | 产出文件 | 跳转 |
|:-----|:---------|:-----|
| {task-1} | {file-path} | [🔗]({relative-link}) |
| {task-2} | {file-path} | [🔗]({relative-link}) |
| ... | ... | ... |

### ❌ 禁止行为
- 任务完成不更新 TODOLIST 状态
- 生成文件不加跳转关联
- 验证报告缺失
```

### 生成器自检

**每次生成模板后，生成器必须自检**：
- [ ] 模板末尾是否包含「⚠️ 模板使用铁律」块？
- [ ] 文件索引表是否列出了本模板预期产生的所有文件？
- [ ] 跳转链接是否为有效的相对路径？

**如自检未通过 → 禁止输出 → 自动追加后重新输出。**

---

## 注意事项

1. **Skill 传递**：生成的模板会自动嵌入相关 Skill 的核心内容
2. **角色选择**：根据任务类型自动选择最合适的执行角色（使用 name 参数）
3. **编排策略**：见上方「任务编排策略：优先并行，按依赖串行」章节
4. **模板复用**：生成后可自行修改后再执行
5. **文件保存**：所有模板会自动保存到 `gstack-templates/` 文件夹，方便追溯
6. **SendMessage 通知**：任务完成后应通过 SendMessage 通知相关角色
7. **文档引用格式**：引用文档路径时，一律使用可点击的 `[链接文本](file:///绝对路径)` 格式（例如 `[N6-TODOLIST](file:///d:/project/documents/N6-TODOLIST.md)`），禁止使用纯文本路径。这样生成的模板在 WorkBuddy 中可以直接点击打开文档。
8. **团队名**：统一使用 `gstack-team` 作为 team_name 参数
9. **阻塞处理规约**：遇阻塞必须先查官方文档→生成MD操作手册→指引用户手动操作。详见「阻塞处理规约：手动操作手册生成（MANDATORY）」章节。
10. **任务完成必做**：每个Task完成后必须写验证报告、更新TODOLIST状态、保存SQL文件、加跳转链接关联。详见「任务完成必做规范（v2.5 新增 · MANDATORY）」章节。
11. **节点收纳规划 (v3.0 · MANDATORY)**：生成模板时必须先设计 DataWorks workflow 树形结构，模板中嵌入收纳指令（CreateWorkflowDefinition + UpdateNode）。每个 agent 创建节点时指定 ContainerId，杜绝"创建后收纳"。详见「节点收纳规划阶段（v3.0 新增 · MANDATORY）」章节。
12. **Flink SQL 铁律 (v3.1 · MANDATORY)**：DataWorks 只能识别每行一个 `@resource_reference`，禁止 `--@resource_reference{"jar1.jar","jar2.jar"}` 合并写法。VVR 11.6 JDBC Connector 不支持 `sink.on-conflict-action`，写 Hologres 必须用 `connector='hologres'`。
13. **SQL 优化门禁 (v3.2 · MANDATORY)**：任何涉及 DDL/DML/DQL 变更的任务，必须自动插入 sql-optimizer 预部署审查（MaxCompute + Hologres 双引擎）。P0 问题阻塞部署，P1/P2 记录 TODOLIST。严禁"上线后变慢再救火"。详见「SQL 优化预检阶段（v3.2 新增 · MANDATORY）」章节和 [sql-optimizer角色规范](file:///D:/gstack_tems/gstack_worktree/sql-optimizer角色规范.md)。
