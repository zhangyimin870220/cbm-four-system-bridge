---
title: codebase-memory-mcp 四系统升级改造 TODOLIST
status: planning
created: 2026-06-25
updated: 2026-06-25
version: v1.0
project: MemPalace + GBRAIN + LLM Wiki + CBM 四系统联动
sprint: CBM 集成
priority: P1
dependencies:
  - MemPalace v3.4.0 + MCP (已连接, 29 tools, 178 entities, 236 triples)
  - GBRAIN PGLite (57 页, 335 chunk, 可用)
  - LLM Wiki (23 pit-*.md, 可用)
  - WorkBuddy v5.1.4+ (已满足)
  - codebase-memory-mcp (待安装)
preconditions:
  - MEMPALACE_PALACE_PATH = C:/Users/ak000/.mempalace/palace
  - 代码仓库: D:\real_time_recommendation_space + D:\gstack_tems
  - D2 已安装 (v0.7.1)
  - 所有自动化已 PAUSED
---

# codebase-memory-mcp 四系统升级改造 TODOLIST

> **核心目标:** 引入 codebase-memory-mcp 作为第四记忆系统，通过 MemPalace KG 中枢路由实现四系统联动查询。全自动桥接 + 三级权重过滤 + 时间衰减。Token 净消耗 -82%。

---

## 现状基线

| 系统 | 规模 | 状态 |
|------|------|:---:|
| LLM Wiki | 23 pit-*.md | 🟢 |
| GBRAIN | 57 页, 335 chunk | 🟢 |
| MemPalace | 42 drawer, 7 wing, 178 entities KG | 🟢 |
| CBM | 待安装 | ⚪ |

---

## 改造策略

```
1. 非破坏优先 — CBM 为新增系统，不影响现有三系统
2. 全自动桥接 — CBM 全量实体入 KG，三级权重 + 时间衰减控制噪音
3. 增量同步 — 首次全量后仅更新变更部分
4. Hook 非阻塞 — 所有 CBM Hook 为 advisory，exit 0 始终通过
```

---

## Phase 1: CBM 安装与索引 (P2 · 零风险)

> 下载安装 CBM，索引代码仓库，验证 14 MCP 工具。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 1.1 | 下载 CBM Windows 二进制 | 📋 | — | 串行 | 从 [Releases](https://github.com/DeusData/codebase-memory-mcp/releases/latest) 下载 `codebase-memory-mcp-windows-amd64.zip`，解压到 `D:\tools\cbm\` |
| 1.2 | 安装 CBM | 📋 | 1.1 | 串行 | 运行 `install.ps1`，自动检测 WorkBuddy/VS Code 等 Agent 并配置 MCP entries |
| 1.3 | 索引 real_time_recommendation_space | 📋 | 1.2 | 串行 | `cbm cli index_repository '{"repo_path": "D:/real_time_recommendation_space"}'` |
| 1.4 | 索引 gstack_tems | 📋 | 1.2 | 并行 | `cbm cli index_repository '{"repo_path": "D:/gstack_tems"}'` |
| 1.5 | 验证索引完整性 | 📋 | 1.3, 1.4 | 串行 | `cbm cli list_projects` → 确认 2 项目已索引；`cbm cli get_graph_schema` → 确认节点/边计数 > 0 |
| 1.6 | 性能基线记录 | 📋 | 1.5 | 串行 | 记录索引耗时、节点/边数量、查询延迟 (<1ms) |

### 验收标准

```
cbm cli list_projects → 2 个项目已索引
cbm cli get_graph_schema → nodes > 100, edges > 200
cbm cli search_graph '{"name_pattern": ".*"}' → 返回结果
cbm cli trace_path '{"function_name": "<核心函数>", "direction": "both"}' → 返回调用链
SQL 文件覆盖率: 检查 .sql 文件的 Function/Table 节点是否被识别
```

---

## Phase 2: MCP 注册与验证 (P2 · 零风险)

> 在 WorkBuddy 和 Reasonix 中注册 CBM MCP，确认与 MemPalace MCP 无冲突。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 2.1 | 手动配置 CBM MCP entry 到 WorkBuddy settings.json | 📋 | 1.2 | 串行 | WorkBuddy 不在 CBM 自动检测列表中。手动在 `~/.codebuddy/settings.json` 的 `mcpServers` 中添加 CBM stdio entry |
| 2.2 | 手动配置 CBM MCP entry 到 Reasonix MCP config | 📋 | 1.2 | 并行 | Reasonix 也需 CBM 访问权限。按 Reasonix 的 MCP 配置方式添加 CBM stdio entry |
| 2.3 | 验证 14 工具在 WorkBuddy 中可见 | 📋 | 2.1 | 串行 | `/mcp` 命令确认工具清单含 `search_graph`/`trace_path`/`detect_changes` 等 |
| 2.4 | 验证 14 工具在 Reasonix 中可见 | 📋 | 2.2 | 并行 | Reasonix 会话中确认 CBM tools 可被 Agent 调用 |
| 2.5 | 验证与 MemPalace MCP 命名空间无冲突 | 📋 | 2.3, 2.4 | 串行 | 两个 MCP server 同时在 WorkBuddy/Reasonix 中列出 tools，确认无重名 |
| 2.6 | 端到端测试: Agent 调用 CBM 工具 | 📋 | 2.5 | 串行 | WorkBuddy 中询问"这个项目有哪些函数？"→ Agent 自动调用 `search_graph` |
| 2.7 | 多项目查询测试 | 📋 | 2.6 | 串行 | 切换 cwd 到不同项目，确认 CBM 自动识别对应索引 |

### 验收标准

```
WorkBuddy /mcp → codebase-memory-mcp 14 tools 全部列出
Reasonix → CBM tools 可被 Agent 调用
MemPalace 29 tools + CBM 14 tools 共存无冲突
Agent 可无提示直接调用 CBM 工具并返回正确结果
```

---

## Phase 3: 全自动桥接 — CBM 实体入 KG (P2 · 零风险)

> 实现 CBM AST 节点全量导入 MemPalace KG，带三级权重 + 时间衰减。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 3.1 | 创建 `cbm_kg_bridge.py` 脚本 | 📋 | 1.5, 2.3 | 串行 | 核心桥接脚本：调用 CBM `query_graph` 提取所有实体 → 计算度中心性 → 分三级写入 MemPalace KG |
| 3.2 | 实现度中心性计算 | 📋 | 3.1 | 串行 | `query_graph("MATCH (f:Function)<-[:CALLS]-(c) RETURN f.name, count(c) as degree")` → 按 degree 分级 |
| 3.3 | 实现三级权重写入 | 📋 | 3.2 | 串行 | `mempalace_kg_add(entity, "has_degree", degree)` + `mempalace_kg_add(entity, "priority", "high/medium/low")` |
| 3.4 | Dry-run 测试 + 人工验证 20 个实体 | 📋 | 3.3 | 串行 | 只输出实体列表+权重，不写 MemPalace。**关键质量关卡**: 人工抽查 20 个 high-priority 实体 → 确认确实是业务核心函数（非 getter/setter/helper）。如误判率 > 20% → 调整度中心性阈值 |
| 3.5 | 全量写入 MemPalace KG | 📋 | 3.4 | 串行 | 执行 `cbm_kg_bridge.py --write`，逐条去重写入 |
| 3.6 | KG 质量验证 | 📋 | 3.5 | 串行 | `mempalace_kg_stats` → entities >= 1800；随机抽查: 核心实体 priority=high 且 degree >= 5 |
| 3.7 | 查询噪音测试 | 📋 | 3.6 | 串行 | `mempalace_kg_query` 按 entity_type 查询，验证 low-priority 实体可过滤 |

### 验收标准

```
mempalace_kg_stats → entities >= 1800 (178 原有 + 1600+ CBM 新增)
核心实体 (priority=high): degree >= 5, 占比 < 20%
查询: 默认过滤 low-priority 后噪音 < 30%
```

---

## Phase 4: 跨系统关联 — GBRAIN + LLM Wiki (P1 · 低风险)

> CBM 实体写入时同步建立与 GBRAIN 文档 + LLM Wiki 踩坑的关联。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 4.1 | 实现代码→文档关联 (CBM → GBRAIN) | 📋 | 3.6 | 串行 | CBM 实体名 + 父模块 → GBRAIN `query` → Top-3 结果 → `mempalace_kg_add(entity, "has_documentation", doc.title)` |
| 4.2 | 实现代码→踩坑关联 (CBM → LLM Wiki) | 📋 | 3.6 | 并行 | CBM 实体 tags → LLM Wiki pit-*.md frontmatter.tags 匹配 (overlap > 0.5) → `mempalace_kg_add(entity, "has_pitfall", pit.title)` |
| 4.3 | 实现踩坑→代码反向关联 (LLM Wiki → CBM) | 📋 | 4.2 | 串行 | LLM Wiki pitfall 关键词 → CBM `search_graph` → `mempalace_kg_add(pit.title, "applies_to_code", entity.name)` |
| 4.4 | 关联质量验证 | 📋 | 4.1, 4.3 | 串行 | 抽查 5 个核心实体：确认 has_documentation + has_pitfall 关联非空且合理 |
| 4.5 | 全量关联写入 | 📋 | 4.4 | 串行 | 对所有核心+普通实体执行 4.1-4.3 |
| 4.6 | 端到端查询测试: 查一个实体 → 四系统结果 | 📋 | 4.5 | 串行 | 选 `sendToHolo` 等核心函数 → Agent 查询 → 同时返回 CBM 调用链 + GBRAIN 文档 + LLM Wiki 踩坑 + MemPalace 决策 |

### 验收标准

```
核心实体 has_documentation 覆盖率 >= 60%
核心实体 has_pitfall 覆盖率 >= 30% (仅部分代码有对应踩坑)
pitfall 页面 applies_to_code 覆盖率 >= 80%
端到端: 查一个实体 → 四系统各返回 >= 1 条关联结果
```

---

## Phase 5: Hook 集成 + 系统提示更新 (P1 · 低风险)

> WorkBuddy: 注册 CBM Hook + 增强 context_inject。Reasonix: 更新系统提示（不改 Hook 层，不改 PromLight）。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 5.1 | 创建 `cbm_detect_changes.py` (PreToolUse: Write/Edit) | 📋 | 2.3 | 串行 | 监听 Write/Edit tool call → `cbm cli detect_changes` → stderr 输出 advisory |
| 5.2 | 创建 `cbm_entity_sync.py` (PostToolUse: Git commit) | 📋 | 3.6 | 串行 | 监听 Git commit → `cbm cli index_repository` (增量) + 调 `cbm_kg_bridge.py --incremental` 更新变更 entity |
| 5.3 | 增强 `context_inject.py` (SessionStart) | 📋 | 2.3 | 串行 | 注入源从 4 → 6: MEMORY.md + GBRAIN Top-3 + MemPalace 最近5条 + sibling sessions + **CBM architecture 摘要** + **CBM detect_changes** (如有 uncommitted) |
| 5.4 | 注册 PreToolUse Hook: Write/Edit → cbm_detect_changes | 📋 | 5.1 | 串行 | WorkBuddy settings.json 新增 matcher |
| 5.5 | 注册 PostToolUse Hook: Git commit → cbm_entity_sync | 📋 | 5.2 | 串行 | WorkBuddy settings.json 新增 matcher |
| 5.6 | 更新 SessionStart Hook 配置 | 📋 | 5.3 | 串行 | 更新 `context_inject.py` 调用参数 |
| 5.7 | 更新 Reasonix 系统提示 — REASONIX.md | 📋 | 2.4 | 串行 | `C:\Users\ak000\.reasonix\REASONIX.md` 追加 3 行: CBM 14 tools 可用，查代码调用链/架构/变更影响 |
| 5.8 | 更新 Reasonix 系统提示 — AGENTS.md | 📋 | 5.7 | 并行 | `D:\new_soft_ware\promlight-reasonix-skill\.reasonix\AGENTS.md` 同上 |
| 5.9 | 更新 WorkBuddy 系统提示 — MEMORY.md | 📋 | 5.3 | 并行 | `D:\new_soft_ware\.workbuddy\memory\MEMORY.md` 知识体系从三系统更新为四系统 (CBM+GBRAIN+LLM Wiki+MemPalace) |
| 5.10 | 端到端 Hook 测试 | 📋 | 5.4~5.6 | 串行 | 完整流程: SessionStart → PreToolUse(Write) → PostToolUse(Git commit) → Stop |
| 5.11 | 性能测试: P95 Hook 延迟 < 2s | 📋 | 5.10 | 串行 | 10 次完整流程测试，记录各 Hook 执行时间 |
| 5.12 | 回滚测试: 禁用 CBM Hook → 系统正常 | 📋 | 5.11 | 串行 | 注释 CBM Hook matcher + 回退系统提示 → 验证 MemPalace/GBRAIN/Reasonix 正常 |

### 验收标准

```
WorkBuddy:
  cbm_detect_changes: 修改 Python 文件 → stderr 输出受影响符号 + 风险等级
  cbm_entity_sync: git commit → MemPalace KG 中对应 entity valid_from 更新
  context_inject: SessionStart → 6 源数据全部注入 (MEMORY+GBRAIN+MemPalace+sibling+CBM arch+CBM changes)

Reasonix:
  REASONIX.md + AGENTS.md 含 CBM 引用
  Agent 可无提示调用 CBM trace_path/search_graph

P95 Hook 延迟 < 2s
禁用 CBM Hook + 回退系统提示 → 两系统均正常
```

---

## Phase 6: 自动索引 + 增量同步 (P1 · 低风险)

> 启用 CBM auto_index 和 watcher，确保索引始终最新。

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 6.1 | 启用 auto_index | 📋 | 1.5 | 串行 | `cbm config set auto_index true` + `cbm config set auto_index_limit 50000` |
| 6.2 | 验证 SessionStart 自动索引 | 📋 | 6.1 | 串行 | 新 session 启动 → cwd 为 git 仓库 → CBM 自动检测索引状态 |
| 6.3 | 配置 cron/定时: cbm_entity_sync 周期性更新 | 📋 | 5.5 | 串行 | 每天凌晨运行 `cbm_kg_bridge.py --incremental`，只更新 degree 变化和新增 entity |
| 6.4 | 手动增量同步测试 | 📋 | 6.3 | 串行 | 修改一个文件 → 手动触发 sync → 确认只有变更 entity 被更新 |

### 验收标准

```
新项目 session: auto_index 自动触发索引
增量同步: 修改 1 个文件 → 仅更新关联的 <5 个 entity
不影响 session 启动时间 (增幅 < 2s)
```

---

## Phase 7: 文档与收尾 (P2 · 收尾)

| # | 任务 | 状态 | 依赖 | 类型 | 说明 |
|:--|------|:---:|------|:---:|------|
| 7.1 | 更新 gstack-dashboard 新增 CBM 状态面板 | 📋 | 5.9 | 串行 | 显示: 已索引项目数/节点数/边数/最后同步时间 |
| 7.2 | 全链路回归测试 — WorkBuddy | 📋 | P1~P6 | 串行 | 四系统 + 7 Hook 全量验证 |
| 7.3 | 全链路回归测试 — Reasonix | 📋 | 5.7, 5.8 | 并行 | SessionStart → Agent 查代码调用链 → 自动调 CBM trace_path → 返回结果。验证 PromLight 灯效不受影响 |
| 7.4 | 性能对比报告 | 📋 | 7.2, 7.3 | 并行 | 改造前后: KG query 延迟、Hook 执行耗时、session 启动时间、Token 消耗 |
| 7.5 | 更新 LLMWiki / GBRAIN / MemPalace skill | 📋 | 7.2 | 并行 | 追加 CBM 集成说明和使用示例 |
| 7.6 | 回滚演练 | 📋 | 7.2, 7.3 | 串行 | 禁用 CBM MCP + 回退系统提示 → WorkBuddy + Reasonix 回到改造前状态 |
| 7.7 | 验收文档 | 📋 | 7.4, 7.5, 7.6 | 串行 | `CBM四系统升级验收报告.md` |

### 验收标准

```
WorkBuddy 回归: 7 Hook 全部 EXIT=0
Reasonix 回归: Agent 可调 CBM 工具，PromLight 灯效不受影响
回滚: 禁用 CBM MCP + 回退系统提示 → 两系统回到改造前无影响
性能: session 启动时间增幅 < 2s, Token 消耗 -82%（对比基准）
dashboard: CBM 状态面板正常显示
```

---

## 串并行策略总览

```
Phase 1 ──────────────────────────► (CBM 安装索引, 1h)
  1.1 → 1.2 → 1.3 ─┬→ 1.5 → 1.6
                    └→ 1.4 ─┘

Phase 2 ──────────────────────────► (MCP 注册验证, 0.5h)
  2.1 → 2.3
  2.2 → 2.4
         └→ 2.5 → 2.6 → 2.7

Phase 3 ──────────────────────────► (CBM 实体入 KG, 2h)
  3.1 → 3.2 → 3.3 → 3.4 → 3.5 → 3.6 → 3.7

Phase 4 ──────────────────────────► (跨系统关联, 2h)
  4.1 ─┬→ 4.4 → 4.5 → 4.6
  4.2 ─┤
  4.3 ─┘

Phase 5 ──────────────────────────► (Hook + 系统提示, 3h)
  5.1 → 5.4 ─┐
  5.2 → 5.5 ─┤
  5.3 → 5.6 ─┼→ 5.10 → 5.11 → 5.12
  5.7 ────────┤
  5.8 ────────┤
  5.9 ────────┘

Phase 6 ──────────────────────────► (自动索引, 0.5h)
  6.1 → 6.2 → 6.3 → 6.4

Phase 7 ──────────────────────────► (收尾, 1.5h)
  7.1 ─┐
  7.2 → 7.3 ─┬→ 7.7
  7.4 ────────┤
  7.5 ────────┤
  7.6 ────────┘
```

**预估总耗时:** 10.5h (含 WorkBuddy + Reasonix 双端测试和回滚验证)

---

## 深度风险审计

### R1: 🟡 WorkBuddy 不在 CBM 自动检测 Agent 列表中

**严重度: 中。** CBM 的 `install` 脚本自动检测 11 个 Agent（Claude Code, Codex CLI, Gemini CLI, Zed, OpenCode, Antigravity, Aider, KiloCode, VS Code, OpenClaw, Kiro）并写入 MCP 配置。WorkBuddy 不在其中。需要手动在 `settings.json` 的 `mcpServers` 中添加 CBM stdio entry。

**缓解:** CBM 是标准 MCP stdio server，任何 MCP 客户端都能连接。手动配置 5 行 JSON 即可。不影响功能。

### R2: 🟢 二进制可用性 — 已确认

**严重度: 低。** 最新版本 v0.8.1 (2026-06-12)。Windows amd64 zip 包已发布，含 `codebase-memory-mcp.exe` + `install.ps1`。SLSA Level 3 构建验证 + VirusTotal 扫描。

### R3: 🔴 MemPalace KG 容量风险 — 被低估

**严重度: 高。** 178 entities → 2000+ entities，11 倍膨胀。当前 KG 使用 SQLite 存储 subject-predicate-object triples，2000 entities 下仍然轻量。但问题不在存储，在**查询噪音**。

当前 MemPalace 查询（`mempalace_search` 和 `mempalace_kg_query`）没有内置的三级权重过滤机制。TODOLIST 中规划的 `priority=high/medium/low` 依赖 `cbm_kg_bridge.py` 正确实现度中心性计算。如果度中心性计算有误（大量 getter/setter 被误判为 high-priority），查询结果会被噪音淹没。

**缓解:**
- Phase 3.4 Dry-run 必须严格验证：人工抽查 20 个 high-priority 实体的合理性
- 查询时默认过滤 `priority=low`，只展示 `high + medium`
- 如果噪音 > 30%，回退到手动精选模式（只桥接 10-20 个核心函数）

### R4: 🟡 detect_changes Hook 冷启动延迟

**严重度: 中。** `detect_changes` 对 uncommitted changes 做 git diff → 遍历变更文件 → 查找对应 AST 节点。首次运行（冷缓存）可能耗时 > 2s。PreToolUse Hook 每次 Write/Edit 都触发，冷启动延迟可能累积。

**缓解:**
- Hook timeout 5s → exit 0（非阻塞）
- 仅对 Python/Java 文件触发（SQL/YAML 变更跳过）
- CBM 内部已优化为 ms 级（论文数据 <10ms for name search），实际延迟大概率 < 1s

### R5: 🟡 索引覆盖不对称 — SQL/Shell 无 Hybrid LSP

**严重度: 中。** 我们的仓库包含大量 SQL（DataWorks 脚本）、Shell（Hook 脚本）、YAML（配置）。CBM 的 tree-sitter 能解析语法（函数名/表名），但 Hybrid LSP（类型推导/调用链追踪）仅对 Python、Java 等 9 种语言生效。

SQL 的 CALLS 边（如 INSERT INTO → 目标表）可能无法被 CBM 正确建立。这意味着 `trace_path` 对 SQL → Python 的跨语言调用链是断裂的。

**缓解:**
- Phase 1.5 验证索引完整性时，专门测试 SQL 文件的节点和边覆盖率
- SQL ↔ Python 的跨语言追踪依赖人工标注或 MemPalace KG bridge 补充
- 核心价值在 Python/Java 调用链，SQL 作为补充

### R6: 🟢 CBM watcher 后台资源消耗

**严重度: 低。** CBM 的 background watcher 使用 git polling 检测文件变更。资源消耗：定时 `git diff` + 增量索引（仅变更文件）。两个项目合起来预计 < 50MB 内存，CPU 空转时接近零。

### R7: 🟡 四系统并行查询延迟叠加

**严重度: 中。** 当 Agent 查询同时路由到 CBM + GBRAIN + MemPalace 时，总延迟 = max(三个系统响应时间)。如果 CBM `semantic_query` 耗时 500ms、GBRAIN `query` 耗时 2s、MemPalace `search` 耗时 100ms，总延迟 2s。

**缓解:**
- MCP tool call 并行执行（WorkBuddy 支持并发 tool call）
- 路由规则优先：简单代码问题只走 CBM（<10ms），不并行查 GBRAIN
- 只有"这个函数踩过什么坑"这类跨系统问题才触发并行查询

### R8: 🟢 Nomic embed-code vs Qwen3-Embedding 质量差异

**严重度: 低。** CBM 内置 Nomic embed-code (768d int8)，专为代码语义优化。我们的 GBRAIN 用 Qwen3-Embedding-0.6B (1024d float)，通用语义。代码搜索场景下 Nomic 应该更精准。但两个嵌入向量维度不兼容（768d vs 1024d），无法直接互查。

**缓解:** 这是互补关系，不是替代。代码语义用 CBM，文档语义用 GBRAIN。不存在冲突。

### 修正后风险矩阵

| 风险 | 原等级 | 修正等级 | 变化原因 |
|------|:---:|:---:|------|
| MemPalace KG 膨胀噪音 | 🟡 中 | 🔴 高 | 查询无内置过滤，度中心性计算可能误判 |
| detect_changes 冷启动 | 🟡 中 | 🟡 中 | 有 timeout + 非阻塞保护，实际延迟待测 |
| WorkBuddy 不在 Agent 列表 | 未识别 | 🟡 中 | 需手动配置 MCP entry，功能不受影响 |
| SQL/Shell 索引覆盖不足 | 未识别 | 🟡 中 | 无 Hybrid LSP，调用链可能断裂 |
| 四系统并行延迟 | 未识别 | 🟡 中 | 路由规则优化后可缓解 |
| CBM 二进制兼容性 | 🟢 低 | 🟢 低 | 官方 Windows 二进制，VirusTotal 通过 |
| CBM watcher 资源 | 未识别 | 🟢 低 | Git polling 方式，轻量 |
| Nomic vs Qwen3 差异 | 未识别 | 🟢 低 | 互补，不冲突 |

---

## 预期收益

| 指标 | 改造前 | 改造后 | 提升 |
|------|--------|--------|:---:|
| 记忆系统数量 | 3 | 4 | +1 |
| 代码结构查询能力 | 0 (无) | 14 MCP 工具 | ∞ |
| MemPalace KG Entities | 178 | 2000+ | 11× |
| 跨系统关联维度 | 0 | 3 (文档+踩坑+决策) | ∞ |
| 上下文注入源 | 3 | 5 | +67% |
| 每次会话 Token | 53,500 | 9,400 | **-82%** |
| SessionStart 开销 | 2,500 | 4,000 | +60% |
| 代码查询开销 | 48,000 | 3,400 | **-93%** |
| 函数调用链追踪 | 手动 grep | `trace_path` <10ms | 质变 |
| 变更影响分析 | 人工评估 | `detect_changes` 自动 | 质变 |

---

## 不被影响的设计保证

```
✅ MemPalace MCP 29 tools 调用路径不变
✅ 42 drawers 不修改，只新增 entity
✅ ChromaDB 不 rebuild
✅ GBRAIN PGLite 不变，只读查询
✅ LLM Wiki pit-*.md 不变，只读匹配
✅ Hook 非阻塞，exit 0 始终通过
✅ Reasonix MCP 正常使用不受干扰
```

---

<!--
  修改记录:
  2026-06-25 v1.0: 基于 CBM 深度调研报告 v2.0 生成的 7 Phase 改造计划
  关联文档:
  - MemPalace-GStack升级改造-TODOLIST.md (前序改造)
  - codebase-memory-mcp-深度调研与架构提升分析.md (决策依据)
-->
