---
name: memory-manager
description: Local memory management for agents. Compression detection, auto-snapshots, and semantic search. Use when agents need to detect compression risk, save context snapshots, search historical memories, or track memory usage patterns.
metadata: {"openclaw":{"requires":{"bins":[]}}}
---

# Memory Manager

Professional-grade memory architecture with semantic/procedural/episodic memory pattern.

## Memory Architecture

### Episodic Memory (What Happened)
- Time-based event logs: `memory/episodic/YYYY-MM-DD.md`
- "What did I do last Tuesday?"

### Semantic Memory (What I Know)
- Facts, concepts, knowledge: `memory/semantic/topic.md`
- "What do I know about payment validation?"

### Procedural Memory (How To)
- Workflows, patterns, processes: `memory/procedural/process.md`
- "How do I deploy the service?"

## Quick Start

### 1. Initialize Memory Structure
```bash
mkdir -p memory/episodic memory/semantic memory/procedural memory/snapshots
```

### 2. Check Compression Risk
Check total size of memory files:
```bash
du -sh memory/episodic/ memory/semantic/ memory/procedural/
find memory/ -name "*.md" | wc -l
```
- <70%: Safe
- 70-85%: WARNING - organize/prune recommended
- >85%: CRITICAL - snapshot now

### 3. Snapshot Before Risky Operations
```bash
cp -r memory/ memory/snapshots/$(date +%Y%m%d-%H%M%S)/
```

### 4. Search by Memory Type
```bash
# Search episodic
grep -ril "query" memory/episodic/

# Search semantic
grep -ril "query" memory/semantic/

# Search procedural
grep -ril "query" memory/procedural/

# Search all
grep -ril "query" memory/
```

### 5. Organize Memories
When writing new memories, categorize them:
- Date-based entries → `memory/episodic/YYYY-MM-DD.md`
- Facts and knowledge → `memory/semantic/topic-name.md`
- Step-by-step processes → `memory/procedural/process-name.md`

## Retrieval Strategy

**Episodic:** Time-based search, date ranges, chronological context
**Semantic:** Topic-based search, fact extraction, knowledge lookup
**Procedural:** Workflow lookup, pattern matching, reusable processes

## Migration from Flat Structure

If you have existing `memory/*.md` files:
1. Back up: `cp -r memory memory.backup`
2. Sort files into episodic/semantic/procedural based on content
3. Preserve originals in `memory/legacy/`

## Stats
Report on request:
- Episodic: X entries, Y size
- Semantic: X topics, Y size
- Procedural: X workflows, Y size
- Growth rate per day
