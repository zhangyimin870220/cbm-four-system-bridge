---
license: MIT
name: gstack-dashboard
description: GStack ç¶æçæ¿èªå¨çæä¸æ´æ°ãè¯»åææ?TODOLIST æä»¶ï¼æåä»»å¡ç¶æãé»å¡é®é¢ãéªè¯æ¥åï¼èªå¨çæ/æ
compatibility: requires python-3.13, cbm, mempalace-mcp
model: deepseek-v4-pro
metadata:
  version: "1.0.0"
compatibility: requires python-3.13, cbm, mempalace-mcp

---

# GStack ç¶æçæ¿èªå¨çæå¨ v1.0

èªå¨èåææ?TODOLIST æä»¶ï¼çæå¯è§åç¶æçæ¿ï¼éæ LLM Wiki å?Gbrain æç´¢ã?
---

## æ ¸å¿åè½

### 1. èªå¨æ«æ TODOLIST æä»¶

**æ«æè·¯å¾**:
```
D:\real_time_recommendation_space\documents\sprint-verification\*-TODOLIST.md
D:\real_time_recommendation_space\documents\todolists\*-TODOLIST.md
D:\real_time_recommendation_space\gstack\*-TODOLIST.md
```

**æåä¿¡æ¯**:
- YAML frontmatter: `status`, `created`, `updated`
- ä»»å¡è¡¨æ ¼: ä»»å¡ ID, ä¼åçº? ç¶æ?`[ ]` / `[x]`
- é»å¡é®é¢: `â ï¸`, `é»å¡`, `blocking`
- éªè¯æ¥åé¾æ¥

---

### 2. çæå¯è§åçæ?
**è¾åºæä»¶**: `D:\real_time_recommendation_space\documents\sprint-verification\GStack-ç¶æçæ?md`

**åå«åå®¹**:
1. **æ»è§ç»è®¡** (ä»»å¡æ°ãå®æçãé»å¡æ°)
2. **Sprint ç¶æç©é?* (S1-S6 åä»»å¡ç¶æ?
3. **é»å¡é®é¢çæ¿** (ææ?â ï¸ é®é¢)
4. **ä¾èµå³ç³»å?* (Mermaid æ ¼å¼)
5. **LLM Wiki éæ** (å¿«éè·³è½¬é¾æ?
6. **Gbrain æç´¢æç¤º** (æç¶æãSprintãå³é®è¯æç´¢)

---

### 3. LLM Wiki éæ

**èªå¨å³è**:
- ä»?TODOLIST ç?`å³è:` å­æ®µæå Wiki é¾æ¥
- çæå¿«éè·³è½¬è¡¨æ ?(æ?Sprint åç»)
- æä¾ Gbrain æç´¢æç¤º

**Wiki è·¯å¾**: `file:///C:/Users/ak000/.workbuddy/wiki-knowledge/wiki/`

---

### 4. Gbrain æç´¢éæ

**æç´¢æ¨¡æ¿** (ç´æ¥å?WorkBuddy ä¸­ä½¿ç?:

```bash
# æç´¢é»å¡é®é¢
Gbrain æç´¢: "é»å¡" "â ï¸" "S4"

# æç´¢éªè¯æ¥å
Gbrain æç´¢: "éªè¯æ¥å" "S4" "PROD"

# æç´¢ Sprint ä»»å¡
Gbrain æç´¢: "S4" "TODOLIST" "P0" "P1"
```

**æç¶ææç´?*:
| ç¶æ?| Gbrain æç´¢å½ä»¤ |
|------|---------------------|
| é»å¡ | `"é»å¡" "â ï¸" "å¾å¤ç?` |
| è¿è¡ä¸?| `"è¿è¡ä¸? "ð" "in_progress"` |
| å·²å®æ?| `"â? "completed" "éªè¯æ¥å"` |

---

## ä½¿ç¨æ¹å¼

### æ¹å¼ 1: æå¨çæ/æ´æ°

**å?WorkBuddy ä¸­è¾å?*:

```
/update-dashboard
```

æ?
```
çæ GStack ç¶æçæ?```

---

### æ¹å¼ 2: èªå¨æ´æ° (Automation)

**åå»ºå®æ¶ä»»å¡** (æ¯æ¥ 9:00):

```bash
automation_update --mode create \
  --name "GStack çæ¿èªå¨æ´æ°" \
  --schedule-type recurring \
  --rrule "FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR;BYHOUR=9;BYMINUTE=0" \
  --prompt "è¯»åææ?TODOLIST æä»¶ï¼æ´æ?GStack-ç¶æçæ?md" \
  --cwd "D:\real_time_recommendation_space"
```

---

### æ¹å¼ 3: ä»»å¡å®æåèªå¨æ´æ?
**å¨ä»»å¡å®æå¿åæ­¥éª¤ä¸­å¢å **:

```markdown
## ä»»å¡å®æå¿å

1. â?æ´æ° TODOLIST ç¶æ?([ ] â?[x])
2. â?åå¥éªè¯æ¥å
3. â?**æ´æ° GStack ç¶æçæ?*  â?æ°å¢
4. â?æ´æ° MEMORY.md
5. â?åæ­¥ LLM Wiki + Gbrain
```

---

## è¾åºæ ¼å¼

### çæ¿ç»æ

```markdown
# GStack ç¶æçæ?
## ð æ»è§ç»è®¡
| ææ  | æ°å?| è¶å¿ |
|------|------|------|
| æ»ä»»å¡æ° | 0 | - |
| å·²å®æ?| 0 | - |
| è¿è¡ä¸?| 0 | - |
| é»å¡ä¸?| 0 | - |

## ð¯ Sprint ç¶æç©é?### S4 - PROD ä¸çº¿
| ä»»å¡ | ç¶æ?| è´è´£äº?| éªè¯æ¥å |
|------|------|--------|------------|
| P0/P1 | â?| data-governor | [é¾æ¥] |

## ð¥ é»å¡é®é¢çæ¿
| åºå· | é®é¢æè¿° | é»å¡ä»»å¡ | ç¶æ?|
|------|----------|----------|------|
| 1 | MC å¤è¡¨ PROD æé | S4-P3 | ð´ å¾å¤ç?|

## ð LLM Wiki éæ
### å¿«éè·³è½?| ææ¡£ç±»å | é¾æ¥ |
|----------|------|
| è¸©åè®°å½ | [pitfall åè¡¨](file:///C:/Users/ak000/.workbuddy/wiki-knowledge/wiki/) |

## ð§  Gbrain æç´¢éæ
### å¨å±æç´¢æç¤º
```bash
Gbrain æç´¢: "S4 PROD ä¸çº¿" "Flink PROD" "Hologres PROD"
```
```

---

## å®ç°é»è¾

### Step 1: æ«æ TODOLIST æä»¶

```python
import glob
import yaml
import re

def scan_todolists():
    """æ«æææ?TODOLIST æä»¶"""
    patterns = [
        r"D:\real_time_recommendation_space\documents\sprint-verification\*-TODOLIST.md",
        r"D:\real_time_recommendation_space\documents\todolists\*-TODOLIST.md",
        r"D:\real_time_recommendation_space\gstack\*-TODOLIST.md"
    ]
    
    todolists = []
    for pattern in patterns:
        todolists.extend(glob.glob(pattern))
    
    return todolists
```

---

### Step 2: æåä»»å¡ç¶æ?
```python
def extract_tasks(todolist_path):
    """ä»?TODOLIST æåä»»å¡"""
    with open(todolist_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # æå YAML frontmatter
    frontmatter = yaml.safe_load(content.split('---')[1])
    
    # æåä»»å¡è¡¨æ ¼
    tasks = []
    for line in content.split('\n'):
        if line.startswith('| P'):
            # è§£æ: | P1 | ð´ | ä»»å¡å?| ð | â?| A |
            parts = line.split('|')
            task = {
                'id': parts[1].strip(),
                'priority': parts[2].strip(),
                'name': parts[3].strip(),
                'status': 'â? if '[x]' in line else 'ð',
                'dependencies': parts[5].strip(),
                'parallel_group': parts[6].strip()
            }
            tasks.append(task)
    
    return frontmatter, tasks
```

---

### Step 3: çæçæ¿

```python
def generate_dashboard(all_tasks):
    """çæç¶æçæ?""
    # ç»è®¡
    total = len(all_tasks)
    completed = sum(1 for t in all_tasks if t['status'] == 'â?)
    in_progress = sum(1 for t in all_tasks if t['status'] == 'ð')
    blocked = sum(1 for t in all_tasks if 'â ï¸' in t['name'])
    
    # çæ Markdown
    md = f"""
# GStack ç¶æçæ?    
## ð æ»è§ç»è®¡
| ææ  | æ°å?|
|------|------|
| æ»ä»»å¡æ° | {total} |
| å·²å®æ?| {completed} |
| è¿è¡ä¸?| {in_progress} |
| é»å¡ä¸?| {blocked} |
| å®æç?| {completed/total*100:.1f}% |
    
## ð¯ Sprint ç¶æç©é?{generate_sprint_matrix(all_tasks)}
    
## ð¥ é»å¡é®é¢çæ¿
{generate_blocking_table(all_tasks)}
    
## ð LLM Wiki éæ
{generate_wiki_links(all_tasks)}
    
## ð§  Gbrain æç´¢éæ
{generate_gbrain_tips(all_tasks)}
"""
    
    # åå¥æä»¶
    with open(r"D:\real_time_recommendation_space\documents\sprint-verification\GStack-ç¶æçæ?md", 'w', encoding='utf-8') as f:
        f.write(md)
```

---

## éæ LLM Wiki

### ä»?TODOLIST æå Wiki é¾æ¥

```python
def extract_wiki_links(todolist_content):
    """æå TODOLIST ä¸­ç Wiki é¾æ¥"""
    # å¹é: [é¾æ¥ææ¬](../path/to/file.md)
    wiki_links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', todolist_content)
    
    return [
        (text, link) for text, link in wiki_links
        if 'wiki' in link or 'pit-' in link or 'manual-' in link
    ]
```

---

### çæ Wiki å¿«éè·³è½¬è¡¨æ ?
```python
def generate_wiki_links(all_tasks):
    """çæ Wiki å¿«éè·³è½¬è¡¨æ ?""
    wiki_links = []
    
    for task in all_tasks:
        if 'å³è:' in task.get('content', ''):
            links = extract_wiki_links(task['content'])
            wiki_links.extend(links)
    
    # å»é
    wiki_links = list(set(wiki_links))
    
    # çæ Markdown è¡¨æ ¼
    md = "| ææ¡£ç±»å | é¾æ¥ |\n|----------|------|\n"
    for text, link in wiki_links:
        md += f"| {text} | [é¾æ¥](file:///C:{link}) |\n"
    
    return md
```

---

## éæ Gbrain

### çæ Gbrain æç´¢æç¤º

```python
def generate_gbrain_tips(all_tasks):
    """çæ Gbrain æç´¢æç¤º"""
    tips = """
## ð§  Gbrain æç´¢éæ
    
### å¨å±æç´¢æç¤º
    
```bash
# æç´¢é»å¡é®é¢
Gbrain æç´¢: "é»å¡" "â ï¸" "S4"
    
# æç´¢éªè¯æ¥å
Gbrain æç´¢: "éªè¯æ¥å" "S4" "PROD"
    
# æç´¢ Sprint ä»»å¡
Gbrain æç´¢: "S4" "TODOLIST" "P0" "P1"
```
    
### æ?Sprint æç´¢
    
| Sprint | Gbrain æç´¢å½ä»¤ |
|--------|---------------------|
"""
    
    # æ?Sprint åç»
    sprints = {}
    for task in all_tasks:
        sprint = task.get('sprint', 'æªç¥')
        if sprint not in sprints:
            sprints[sprint] = []
        sprints[sprint].append(task)
    
    for sprint, tasks in sprints.items():
        keywords = ' '.join([t['name'][:10] for t in tasks[:3]])
        tips += f"| {sprint} | `Gbrain æç´¢: \"{sprint}\" \"{keywords}\"` |\n"
    
    return tips
```

---

## èªå¨æ´æ°éç½®

### æ¹æ¡ A: ä½¿ç¨ Automation (æ¨è)

```bash
# åå»º Automation
automation_update --mode create \
  --name "GStack çæ¿èªå¨æ´æ°" \
  --schedule-type recurring \
  --rrule "FREQ=DAILY;BYHOUR=9;BYMINUTE=0" \
  --cwd "D:\real_time_recommendation_space" \
  --prompt "
    1. è¯»åææ?TODOLIST æä»¶ (documents/sprint-verification/*TODOLIST*.md)
    2. æåä»»å¡ç¶æãé»å¡é®é¢ãéªè¯æ¥åé¾æ?    3. æ´æ° GStack-ç¶æçæ?md
    4. æäº¤åæ´ (git commit)
"
```

---

### æ¹æ¡ B: ä½¿ç¨ Hook (ä»»å¡å®æåèªå¨æ´æ?

**å?.workbuddy/hooks/ ä¸åå»?hook**:

```python
# .workbuddy/hooks/post-task-complete.py
    
def on_task_complete(task_id):
    """ä»»å¡å®æåèªå¨æ´æ°çæ?""
    # è¯»åææ?TODOLIST
    todolists = scan_todolists()
    
    # æåä»»å¡ç¶æ?    all_tasks = []
    for tl in todolists:
        _, tasks = extract_tasks(tl)
        all_tasks.extend(tasks)
    
    # çæçæ¿
    generate_dashboard(all_tasks)
    
    # Git commit
    os.system('git -C D:/real_time_recommendation_space add .')
    os.system('git -C D:/real_time_recommendation_space commit -m "chore: update dashboard"')
```

---

## éªè¯

### éªè¯ 1: æå¨çæçæ¿

```
å?WorkBuddy ä¸­è¾å?
/update-dashboard
```

**é¢æç»æ**:
- â?çæ `GStack-ç¶æçæ?md`
- â?åå« S1-S6 ææä»»å¡ç¶æ?- â?åå«é»å¡é®é¢è¡¨æ ¼
- â?åå« LLM Wiki é¾æ¥
- â?åå« Gbrain æç´¢æç¤º

---

### éªè¯ 2: æ£æ¥èªå¨æ´æ?
**åå»º Automation å?*:
1. ç­å¾æ¬¡æ¥ 9:00
2. æ£æ?`GStack-ç¶æçæ?md` æ¯å¦æ´æ°
3. æ£æ?Git log æ¯å¦æèªå¨æäº?
---

## æéææ¥

### é®é¢ 1: çæ¿æªæ´æ?
**å¯è½åå **:
- Automation æªå¯ç?- TODOLIST è·¯å¾éè¯¯
- æéä¸è¶³ (æ æ³åå¥æä»¶)

**è§£å³æ¹æ¡**:
```bash
# æ£æ?Automation ç¶æ?automation_update --mode view --id <automation-id>
    
# æå¨è¿è¡ä¸æ¬?/update-dashboard
```

---

### é®é¢ 2: Wiki é¾æ¥ä¸æ­£ç¡?
**å¯è½åå **:
- TODOLIST ä¸­é¾æ¥æ ¼å¼éè¯?- Wiki è·¯å¾åæ´

**è§£å³æ¹æ¡**:
- æ£æ?TODOLIST ç?`å³è:` å­æ®µ
- æ´æ° Wiki è·¯å¾éç½®

---

### é®é¢ 3: Gbrain æç´¢æ ç»æ?
**å¯è½åå **:
- Gbrain æªåæ­¥ææ?Wiki
- æç´¢å³é®è¯ä¸åç¡®

**è§£å³æ¹æ¡**:
```bash
# éæ°åæ­¥ Gbrain
cd ~/gbrain && bun run src/cli.ts sync --repo ~/brain --no-pull
    
# ä½¿ç¨æ´åç¡®çå³é®è¯?Gbrain æç´¢: "S4" "PROD" "Flink"
```

---

## æ»ç»

**GStack ç¶æçæ?* æä¾äº?
1. â?**å¯è§å?* - ä¸ç®äºç¶çä»»å¡ç¶æ?2. â?**éæ** - LLM Wiki + Gbrain æ ç¼éæ
3. â?**èªå¨å?* - å®æ¶æ´æ° or ä»»å¡å®æåèªå¨æ´æ?4. â?**å¯æä½?* - ç¹å»é¾æ¥è·³è½¬, Gbrain æç´¢æç¤º

**ä¸ä¸æ­?*:
1. è¿è¡ `/update-dashboard` çæé¦æ¬¡çæ¿
2. åå»º Automation å®ç°æ¯æ¥èªå¨æ´æ°
3. å¨ä»»å¡å®æå¿åä¸­å¢å "æ´æ°çæ¿"æ­¥éª¤


> **CBM integration (v3.5):** This skill supports CBM (codebase-memory-mcp) for code-level analysis. Use trace_path for call chains, detect_changes for impact, get_architecture for architecture overview.