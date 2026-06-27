# Architecture

## Overview

Mersi OS is a layered operating system for Claude Code. It sits between your intent and Claude's execution, routing tasks to the right methodology, enforcing quality patterns, and keeping knowledge alive across sessions.

```
┌─────────────────────────────────────────────────────┐
│                     You                             │
│            (intent, task, question)                 │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│                  CLAUDE.md                          │
│         (Harness - always-on rules)                 │
│  - Model routing (Haiku / Sonnet / Opus / Fable)    │
│  - Workflow patterns (Fanout, Loop, Adversarial)    │
│  - Data-Outside / RLM principle                     │
│  - Completion proof enforcement                     │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│              Skill Auto-Router                      │
│         (orchestration/skill-router.py)             │
│  - Matches task to registered skills                │
│  - Returns: direct / potential / cybersecurity      │
│  - Uses REGISTRY.json + synonym expansion           │
└──────┬───────────────┬──────────────────────────────┘
       │               │
┌──────▼──────┐  ┌─────▼────────────────────────────┐
│  Sub-Agents │  │           Skills (20 core)        │
│  (fresh ctx)│  │  graphify, incoming-intel,        │
│  Haiku /    │  │  content-loop, loop-build,        │
│  Sonnet     │  │  github-publish, skill-creator... │
└──────┬──────┘  └─────┬────────────────────────────┘
       │               │
┌──────▼───────────────▼──────────────────────────────┐
│                   Output                            │
│  Code / Docs / Analysis / Content / Config          │
└─────────────────────────────────────────────────────┘
```

## Three Core Principles

### 1. Harness Discipline (CLAUDE.md)

Always-on rules enforced every session:

| Rule | What it does |
|------|-------------|
| Anti-Context-Rot | Splits work into sub-agents before context degrades |
| Data-Outside (RLM) | Reads metadata first, recurses into files with fresh sub-agents |
| Workflow Patterns | Chooses Fanout/Loop/Adversarial/Tournament before starting |
| Completion Proof | Never reports "done" without verifiable evidence |
| Model Routing | 6-tier: Haiku -> Gemini -> OpenAI -> Sonnet -> Fable -> Opus |

### 2. Skill System

Skills are methodology files - not code, not agents. Each skill is a `SKILL.md` with:
- Frontmatter: name, description, tags (used by router)
- When to use
- Step-by-step process
- Examples
- Lessons learned (auto-appended by `skill-evolve.py`)

Skills are applied silently by Claude when the router matches them.

### 3. RLM (Recursive Language Model) Principle

Inspired by MIT research showing 500x better reasoning when data stays outside context.

```
Traditional approach:           RLM approach:
Read file 1 → context          Read metadata only
Read file 2 → context          ↓
Read file 3 → context          Sub-agent (clean head) → file 1
Context bloated → degraded     Sub-agent (clean head) → file 2
quality                        Sub-agent (clean head) → file 3
                               Aggregator → collects results
                               Clean final output
```

Trigger: any task with >3 files or large data volume.

## Orchestration Scripts

| Script | Purpose |
|--------|---------|
| `skill-router.py` | Match task description to registered skills using keyword + synonym search |
| `skill-register.py` | Add new skill to REGISTRY.json + INDEX.md + ROUTER_REGISTRY.md in one command |
| `skill-evolve.py` | Append lessons learned to SKILL.md after each use |
| `skill-usage.py` | Log success/adjusted/failed outcomes per skill |
| `audit.py` | Health check: find stale skills, broken paths, unused entries |

## Skill Lifecycle

```
Create  →  Register  →  Apply  →  Evolve  →  Deprecate
  │            │           │          │           │
SKILL.md   REGISTRY   Claude       Lessons     Archived
template   .json       uses it     appended    or replaced
```

After every skill application:
- Worked: `skill-usage.py log <id> "<task>" success`
- Needed adjustment: `skill-evolve.py learn <id> "<problem>" "<fix>"` then log `adjusted`
- Didn't help: `skill-evolve.py learn <id> "<problem>" "<alternative>"` then log `failed`

## Model Routing Logic

```
Task arrives
│
├─ Classification / tagging / routing → Haiku (fastest, cheapest)
├─ Summarization / drafting / reading → Gemini (broad context, cheap)
├─ Focused coding / tests / patches → OpenAI → fallback Sonnet
├─ Engineering / multi-file / debug → Sonnet (default)
├─ Creative / narrative / storytelling → Fable (most original)
└─ Architecture / security / risky → Opus (deep reasoning)
```

Never escalate more than one tier without trying the cheaper one first.
