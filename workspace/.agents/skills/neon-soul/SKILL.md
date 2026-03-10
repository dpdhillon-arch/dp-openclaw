---
name: neon-soul
version: 0.4.5
description: "Automated soul synthesis for AI agents. Extracts identity from memory files, promotes recurring patterns to axioms (N>=3), generates SOUL.md with full provenance tracking."
metadata: {"openclaw":{"requires":{"bins":[]}}}
---

# NEON-SOUL — Automated Identity Synthesis

Extracts identity patterns from your memory files, identifies recurring behavioral patterns, and promotes them to axioms when they recur 3+ times (N>=3). Generates `SOUL.md` with full provenance tracking.

## When to Use

- After significant memory accumulation (weekly recommended)
- When SOUL.md feels outdated or doesn't reflect current behavior
- When you want to audit what patterns have emerged
- To ensure consistent personality across sessions

## How It Works

1. **Scan**: Read memory files (MEMORY.md, corrections, learnings, session logs)
2. **Extract**: Identify behavioral signals and recurring patterns
3. **Threshold**: Patterns must appear 3+ times (N>=3) to become axioms
4. **Provenance**: Each axiom traces back to the evidence that produced it
5. **Generate**: Write updated `SOUL.md` with axioms and sources

## Synthesis Process

### Manual Trigger
Review memory files and extract patterns:

```bash
# Check what memory files exist
find ~/self-improving -name "*.md" 2>/dev/null
ls memory/ 2>/dev/null
cat MEMORY.md 2>/dev/null | head -50
```

### Pattern Extraction
For each memory file, identify:
- Recurring behavioral traits (e.g., "always explains trade-offs")
- Consistent preferences (e.g., "prefers concise output")
- Communication patterns (e.g., "uses bullet points over paragraphs")
- Decision-making tendencies

### Axiom Promotion (N>=3)
A pattern becomes an axiom when:
- Observed in 3+ distinct contexts/sessions
- Not contradicted by more recent patterns
- Represents genuine behavioral tendency

### SOUL.md Structure
```markdown
# SOUL.md

## Core Truths
[Axioms with highest confidence — N>=5]

## Boundaries
[What the agent will/won't do]

## The Vibe
[Communication style, personality traits]

## Provenance
[Each axiom linked to evidence sources]
```

## Status Check
Review `.neon-soul/state.json` for:
- Last synthesis timestamp
- Signal and axiom counts
- Dimension coverage

## Rollback
Previous SOUL.md versions stored in `.neon-soul/backups/`
Restore with: `cp .neon-soul/backups/SOUL.md.{timestamp} SOUL.md`

## Key Principles
- **Incremental**: Only processes new/changed files
- **Conservative**: N>=3 threshold prevents premature axioms
- **Transparent**: Full provenance chain for every axiom
- **Local**: All data stays on your machine
- **Reversible**: Backups of every version
