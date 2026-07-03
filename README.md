# cbm-four-system-bridge

CBM (codebase-memory-mcp) 四系统记忆架构桥接项目。在 WorkBuddy + Reasonix 双端实现 CBM、MemPalace、GBRAIN、LLM Wiki 四系统联动。

<p align="center">
  <img src="docs/03-架构图.svg" alt="四系统架构" width="100%">
</p>

## 四系统分工

| 系统 | 回答 | 数据 |
|------|------|------|
| **CBM** | 代码怎么写的？谁调用谁？ | AST 代码图, 14 MCP tools |
| **GBRAIN** | 有什么文档？架构怎么设计的？ | 全文档语义索引 |
| **LLM Wiki** | 踩过什么坑？触发条件？ | 23 pit-*.md 结构化经验 |
| **MemPalace** | 当时为什么这样写？什么决策？ | 522 entities KG, 1672 triples |

## 安装 (5 步)

1. **安装 CBM**: 下载 [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp/releases) Windows 二进制，解压到 `D:\tools\cbm\`
2. **索引项目**: `cbm cli index_repository '{"repo_path": "D:/real_time_recommendation_space"}'`
3. **MCP 配置**: 按 `config/` 目录中的 patch 文件修改 WorkBuddy 和 Reasonix 的 MCP 配置
4. **系统提示**: 将 `config/reasonix-system-prompt.txt` 追加到 Reasonix 的 `system_prompt`
5. **Hook 脚本**: 将 `hooks/` 目录下的脚本复制到 `.codebuddy/hooks/`，按 `config/settings-hooks.json.patch` 添加 matcher

## 文件结构

```
cbm-four-system-bridge/
├── scripts/
│   └── cbm_kg_bridge.py         # CBM AST → MemPalace KG 桥接 (--dry-run/--write/--incremental/--link-docs/--link-pitfalls)
├── hooks/
│   ├── cbm_detect_changes.py    # PreToolUse: 代码变更影响分析
│   └── cbm_entity_sync.py       # PostToolUse: Git commit 增量同步
├── config/                       # 外部配置文件记录
├── docs/                         # 调研报告 + TODOLIST + 架构图
├── templates/                    # GStack 任务模板
├── skills/                       # 🆕 v1.2: AgentSkills 标准合规 skills (gstack-*, grill-me, d2, cbm-bridge)
└── gstack-skills/                # GStack 6 skills CBM 集成版 (历史归档)
```

## 验证

```bash
# CBM 索引状态
cbm cli list_projects

# KG 桥接状态
python scripts/cbm_kg_bridge.py --dry-run

# 端到端: Reasonix 中问 "查 execute_sql 的调用链和关联信息"
# Agent 应自动调 CBM trace_path + MemPalace kg_query
```

## 依赖

- [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) v0.8.1+
- MemPalace v3.4.0+ (MCP)
- Python 3.13+
- WorkBuddy v5.1.4+ / Reasonix v1.12.0+

## License

MIT
