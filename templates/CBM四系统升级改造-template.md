# CBM 四系统升级改造 — GStack 任务模板

> **生成时间:** 2026-06-25 | **来源:** [codebase-memory-mcp-四系统升级改造-TODOLIST.md](file:///d:/new_soft_ware/documents/codebase-memory-mcp-四系统升级改造-TODOLIST.md)
> **自动化程度:** 首次安装手动 + Phase 3.4 人工验证，之后全自动

---

## 依赖关系

```
// ========== CBM 四系统升级 ==========
// 依赖关系：
//   Phase 1（手动）: P1.1 → P1.2 → P1.3 ∥ P1.4 → P1.5 → P1.6
//   Phase 2（手动）: P2.1 ∥ P2.2 → P2.3 ∥ P2.4 → P2.5 → P2.6 → P2.7
//   Phase 3（开发）: P3.1 → P3.2 → P3.3 → P3.4(🔴关键质量关卡) → P3.5 → P3.6 → P3.7
//   Phase 4（开发）: P4.1 ∥ P4.2 → P4.3 → P4.4 → P4.5 → P4.6
//   Phase 5（开发+配置）: P5.1 ∥ P5.2 ∥ P5.3 ∥ P5.7 → 集成 → 测试
//   Phase 6（配置）: P6.1 → P6.2 → P6.3 → P6.4
//   Phase 7（收尾）: P7.2 ∥ P7.3 → P7.4 ∥ P7.5 → P7.6 → P7.7
```

---

## ⚠️ 生成前校验

- [LLM Wiki] 无相关踩坑记录（CBM 未安装过）
- [GBRAIN] 无 CBM 相关历史文档
- [MemPalace] 178 entities KG，查询正常
- [Skill 选型] 本项目为基础设施改造，不使用 DataWorks/阿里云 skill
- ⚠️ **R3 风险提示** — Phase 3.4 Dry-run 人工验证是关键质量关卡，不可跳过

---

## 📋 Phase 1: CBM 安装与索引（手动操作）

```javascript
// ========== Phase 1: 手动操作 ==========
// 以下步骤由用户直接在终端执行，非 Agent 任务

// P1.1: 下载 CBM Windows 二进制
// 浏览器打开 https://github.com/DeusData/codebase-memory-mcp/releases/latest
// 下载 codebase-memory-mcp-windows-amd64.zip (v0.8.1)
// 解压到 D:\tools\cbm\

// P1.2: 安装
// 在 PowerShell 中 cd D:\tools\cbm && .\install.ps1

// P1.3: 索引主项目
// D:\tools\cbm\codebase-memory-mcp.exe cli index_repository '{"repo_path": "D:/real_time_recommendation_space"}'

// P1.4: 索引 GStack（与 P1.3 可并行，但建议串行避免 IO 竞争）
// D:\tools\cbm\codebase-memory-mcp.exe cli index_repository '{"repo_path": "D:/gstack_tems"}'

// P1.5: 验证
// D:\tools\cbm\codebase-memory-mcp.exe cli list_projects
// D:\tools\cbm\codebase-memory-mcp.exe cli get_graph_schema

// P1.6: 基线测试
// D:\tools\cbm\codebase-memory-mcp.exe cli search_graph '{"name_pattern": ".*"}'
// D:\tools\cbm\codebase-memory-mcp.exe cli trace_path '{"function_name": "<核心函数>", "direction": "both"}'
```

**验收:**
- `list_projects` → 2 项目已索引
- `get_graph_schema` → nodes > 100, edges > 200
- SQL 文件 Function/Table 节点被识别

---

## 📋 Phase 2: MCP 注册（手动操作 + 验证）

```javascript
// ========== Phase 2: MCP 配置 ==========

// P2.1: WorkBuddy MCP entry
// 编辑 ~/.codebuddy/settings.json，在 mcpServers 中添加:
// "codebase-memory-mcp": {
//   "command": "D:/tools/cbm/codebase-memory-mcp.exe",
//   "args": []
// }

// P2.2: Reasonix MCP entry
// 按 Reasonix 的 MCP 配置方式添加相同的 CBM stdio entry

// 重启 WorkBuddy + Reasonix
// P2.3: WorkBuddy 中 /mcp → 确认 14 tools 可见
// P2.4: Reasonix 会话中确认 CBM tools 可被调用
// P2.5: 确认 MemPalace 29 tools + CBM 14 tools 无命名冲突

// P2.6: 端到端测试
// 在 WorkBuddy 中问: "这个项目有哪些函数？列出前5个" → Agent 应自动调 search_graph
```

---

## 📋 Phase 3: 全自动桥接（架构开发）

```javascript
// ========== Phase 3: cbm_kg_bridge.py 开发 ==========

Task(name="architect", team_name="gstack-team", prompt=`
## 任务: CBM 实体桥接到 MemPalace KG

### Skill 参考
mempalace (MCP 29 tools):
- mempalace_kg_add — 添加 KG 关系
- mempalace_kg_query — 查询 KG
- mempalace_kg_stats — 统计概览

codebase-memory-mcp (MCP 14 tools):
- query_graph — Cypher 查询实体和关系
- search_graph — 结构搜索

### 产出文件
D:\\new_soft_ware\\scripts\\hooks\\cbm_kg_bridge.py

### 核心逻辑
1. 通过 CBM query_graph 提取所有 Function/Class 实体:
   MATCH (f:Function)<-[:CALLS]-(c) RETURN f.name, count(c) as degree
2. 度中心性分级:
   - degree >= 5 → priority="high" (核心)
   - degree 2-4  → priority="medium" (普通)
   - degree <= 1 → priority="low" (叶子, getter/setter/helper)
3. 逐条写入 MemPalace KG:
   mempalace_kg_add(entity.name, "has_degree", degree)
   mempalace_kg_add(entity.name, "priority", priority)
4. 支持 --dry-run (仅输出不写入) 和 --write (写入)
5. 支持 --incremental (仅更新变更 entity，用于 Phase 6)

### ⚠️ 关键质量关卡 (P3.4)
--dry-run 后人工抽查 20 个 high-priority 实体:
- 确认是业务核心函数 (如 ProcessOrder, sendToHolo)
- 非 getter/setter/helper (排除 __init__, get_*, set_*, parse_*, helper_*, util_*)
- 如误判率 > 20% → 上调 degree 阈值到 8 → 重跑

### 输出要求
- cbm_kg_bridge.py 脚本提交到 D:\\new_soft_ware\\scripts\\hooks\\
- mempalace_kg_stats → entities >= 1800
- 核心实体 (priority=high): degree >= 5, 占比 < 20%
- 默认过滤 low-priority 后噪音 < 30%

### 完成后
SendMessage(recipient="data-governor", content="CBM KG 桥接完成，entities=N，核心实体占比=X%")
`)
```

---

## 📋 Phase 4: 跨系统关联（架构开发）

```javascript
// ========== Phase 4: 跨系统关联 ==========
// P4.1 和 P4.2 并行开发

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P4.1: 代码→文档关联 (CBM → GBRAIN)

### 依赖
Phase 3 KG 就绪

### 核心逻辑
1. 遍历 CBM 核心+普通实体 (priority=high/medium)
2. 对每个实体: 实体名 + 父模块名 → GBRAIN query
3. Top-3 文档结果 → mempalace_kg_add(entity.name, "has_documentation", doc.title, source_file="gbrain")
4. 去重: 同一 entity + 同一 doc 不重复写入

### 产出
集成到 cbm_kg_bridge.py 的 --link-docs 模式

### 验收
核心实体 has_documentation 覆盖率 >= 60%
`)

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P4.2: 代码→踩坑关联 (CBM → LLM Wiki)

### 依赖
Phase 3 KG 就绪

### 核心逻辑
1. 遍历 CBM 核心实体
2. 提取实体 tags: 文件名/模块名/注释关键词
   例: HoloSinkWriter → tags: ["holo", "sink", "writer", "flink"]
3. 匹配 LLM Wiki pit-*.md 的 frontmatter.tags (overlap > 0.5)
4. mempalace_kg_add(entity.name, "has_pitfall", pit.title, source_file="wiki")
5. 反向关联 (P4.3): 每个 pitfall 关键词 → CBM search_graph → mempalace_kg_add(pit.title, "applies_to_code", entity.name)

### 产出
集成到 cbm_kg_bridge.py 的 --link-pitfalls 模式

### 验收
核心实体 has_pitfall 覆盖率 >= 30%
pitfall 页面 applies_to_code 覆盖率 >= 80%
`)

// P4.6: 端到端验证
// Agent 查询 "sendToHolo" → 四系统各返回 >= 1 条关联结果
```

---

## 📋 Phase 5: Hook 集成 + 系统提示（开发+配置）

```javascript
// ========== Phase 5: 并行开发 4 个模块 ==========

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P5.1: cbm_detect_changes.py (PreToolUse Hook)

### 路径
D:\\new_soft_ware\\.codebuddy\\hooks\\cbm_detect_changes.py

### 核心逻辑
1. 从 stdin 读取 hook payload: tool_name, cwd
2. 仅当 tool_name 匹配 Write|Edit|multi_edit 时执行
3. subprocess.run(["D:/tools/cbm/codebase-memory-mcp.exe", "cli", "detect_changes",
   json.dumps({"repo_path": cwd})], timeout=5)
4. 提取受影响符号名称 + 风险等级 → stderr 输出
5. timeout 或异常 → exit 0 (非阻塞)

### 参考
现有 D:\\new_soft_ware\\.codebuddy\\hooks\\pitfall_detect.py (同结构，PreToolUse 模式)

### 输出要求
- 脚本提交
- 修改 Python 文件 → stderr 输出 "⚠️ 影响: FunctionX (HIGH), ClassY (MEDIUM)"
`)

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P5.2: cbm_entity_sync.py (PostToolUse Hook)

### 路径
D:\\new_soft_ware\\.codebuddy\\hooks\\cbm_entity_sync.py

### 核心逻辑
1. 从 stdin 读取 hook payload: tool_name, tool_input
2. 仅当 tool_name=bash 且 tool_input 含 git.*commit 时执行
3. 运行 cbm cli index_repository (增量索引)
4. 调 cbm_kg_bridge.py --incremental (仅更新变更 entity 的 valid_from)
5. exit 0 始终

### 输出要求
- 脚本提交
- git commit 后 → MemPalace KG 中对应 entity valid_from 更新
`)

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P5.3: 增强 context_inject.py (SessionStart Hook)

### 路径
D:\\new_soft_ware\\.codebuddy\\hooks\\context_inject.py

### 改动
在现有 ThreadPoolExecutor (4 源) 基础上新增 2 个 future:
- S5: CBM architecture 摘要
  subprocess.run(["D:/tools/cbm/codebase-memory-mcp.exe", "cli", "get_architecture",
  json.dumps({"repo_path": current_cwd})], timeout=5)
  → 提取 languages/entry_points/hotspots 摘要
- S6: CBM detect_changes (仅当 git status --porcelain 非空时)
  → 提取 affected_symbols 摘要

### 约束
- 独立 timeout 5s，失败不阻塞 SessionStart
- 与现有 4 源并行执行，不增加总延迟
- exit 0 始终

### 输出要求
- 脚本更新
- SessionStart → stderr 输出 6 源数据摘要
`)

// ========== P5.7-P5.9: 系统提示更新（并行） ==========

Task(name="architect", team_name="gstack-team", prompt=`
## 任务 P5.7-P5.9: 系统提示更新

### 改动文件 (3 个，可并行编辑)

1. C:\\Users\\ak000\\.reasonix\\REASONIX.md
   在 "## 🔄 SESSION INIT" 段后追加:
   "4. CBM (codebase-memory-mcp) available — 14 tools for code structure queries (trace_path, search_graph, get_architecture, detect_changes). Use when agent needs to understand code call chains or change impact."

2. D:\\new_soft_ware\\promlight-reasonix-skill\\.reasonix\\AGENTS.md
   同上

3. D:\\new_soft_ware\\.workbuddy\\memory\\MEMORY.md
   知识体系从三系统更新为四系统:
   - 新增: CBM (~/.cache/codebase-memory-mcp/) — SQLite AST 知识图谱, 14 MCP tools, 代码调用链追踪

### 不改动
- settings.json (Hook 层不碰)
- reasonix_hook_wrapper.py (PromLight 灯效不动)
- agent_hook.py (不动)

### 输出要求
- 3 个文件更新完成
- Reasonix 会话中 Agent 可无提示调用 CBM trace_path
`)

// ========== P5.10-P5.12: 集成测试 ==========
// 端到端: SessionStart → Agent 见 CBM arch 摘要 → Write → detect_changes advisory → commit → entity sync
// P95 延迟 < 2s → 回滚验证
```

---

## 📋 Phase 6: 自动索引配置

```javascript
Task(name="architect", team_name="gstack-team", prompt=`
## 任务: CBM 自动索引 + 增量同步

### P6.1-P6.2: 启用 auto_index
1. cbm config set auto_index true
2. cbm config set auto_index_limit 50000
3. 新 session 启动 → cwd 为 git 仓库 → CBM 自动检测索引状态

### P6.3: 定时增量同步
配置 Windows Task Scheduler: 每天凌晨运行
D:\\new_soft_ware\\scripts\\hooks\\cbm_kg_bridge.py --incremental
只更新 degree 变化和新增 entity，不重写全量

### P6.4: 手动增量同步测试
1. 修改一个 Python 文件 (新增一个函数)
2. 手动触发 sync
3. 确认只有变更 entity 被更新 (<5 个 entity)

### 验收
- 新项目 session: auto_index 自动触发
- 增量同步正确，不影响 session 启动 (<2s)
`)
```

---

## 📋 Phase 7: 文档与收尾

```javascript
// ========== Phase 7: 文档+测试 并行 ==========

Task(name="technical-writer", team_name="gstack-team", prompt=`
## 任务 P7.5: 更新 skill 文档

### 改动文件
- LLMWiki skill: 追加 CBM 集成说明（代码调用链查询）
- GBRAIN skill: 追加 CBM 与 GBRAIN 的分工说明
- MemPalace skill: 追加 CBM KG bridge 说明 (178→2000+ entities)

### 输出
更新后的 SKILL.md 文件，含使用示例
`)

Task(name="retro-engineer", team_name="gstack-team", prompt=`
## 任务 P7.2-P7.4: 全链路回归 + 性能对比

### WorkBuddy 回归
1. SessionStart → 6 源注入正常
2. PreToolUse Write → detect_changes advisory 输出
3. PostToolUse Git commit → entity sync 触发
4. Stop → mem_store 正常
5. 7 Hook 全部 EXIT=0

### Reasonix 回归
1. SessionStart → PromLight 绿灯呼吸正常
2. Agent 查 "sendToHolo 调用链" → 自动调 CBM trace_path → 返回结果
3. 其他事件灯效不受影响

### 性能对比
| 指标 | 改造前 | 改造后 |
| KG entities | 178 | N |
| SessionStart 延迟 | Xms | Yms |
| 代码查询 Token | 基线 | 新值 |
| Hook 执行时间 | 基线 | P95 |

### 输出
D:\\new_soft_ware\\documents\\CBM四系统升级验收报告.md
`)

Task(name="qa-lead", team_name="gstack-team", prompt=`
## 任务 P7.6: 回滚演练

### 步骤
1. 禁用 CBM MCP entry (两个 settings.json)
2. 回退 3 个系统提示文件 (REASONIX.md/AGENTS.md/MEMORY.md)
3. 注释 2 个 CBM Hook matcher (PreToolUse + PostToolUse)
4. 重启 WorkBuddy + Reasonix
5. 验证: MemPalace MCP 正常, GBRAIN 正常, LLM Wiki 正常, PromLight 正常

### 验收
系统回到改造前三系统模式，零异常
`)
```

---

## ⚠️ 模板使用铁律（生成器自动追加 · v3.3）

> **使用此模板执行任务时，每完成一个 Task，必须立即执行以下操作：**

### 📋 每个 Task 完成后必做
1. **更新 TODOLIST 状态**: 将对应任务 `📋` → `✅`，编辑 [codebase-memory-mcp-四系统升级改造-TODOLIST.md](file:///d:/new_soft_ware/documents/codebase-memory-mcp-四系统升级改造-TODOLIST.md)
2. **文件跳转关联**: 在 TODOLIST 中加跳转链接
3. **写验证报告**: 存 `documents/reports/S-CBM-{N}-验证报告.md`

### 🔗 本模板产生的文件索引
| 任务 | 产出文件 | 跳转 |
|:-----|:---------|:-----|
| P3 | cbm_kg_bridge.py | `scripts/hooks/cbm_kg_bridge.py` |
| P5.1 | cbm_detect_changes.py | `.codebuddy/hooks/cbm_detect_changes.py` |
| P5.2 | cbm_entity_sync.py | `.codebuddy/hooks/cbm_entity_sync.py` |
| P5.3 | context_inject.py (增强) | `.codebuddy/hooks/context_inject.py` |
| P5.7 | REASONIX.md (更新) | `~/.reasonix/REASONIX.md` |
| P5.8 | AGENTS.md (更新) | `promlight-reasonix-skill/.reasonix/AGENTS.md` |
| P5.9 | MEMORY.md (更新) | `.workbuddy/memory/MEMORY.md` |
| P7.7 | 验收报告 | `documents/CBM四系统升级验收报告.md` |

### ❌ 禁止行为
- 跳过 Phase 3.4 Dry-run 人工验证（🔴 关键质量关卡）
- 任务完成不更新 TODOLIST 状态
- 生成文件不加跳转关联
- 验证报告缺失
