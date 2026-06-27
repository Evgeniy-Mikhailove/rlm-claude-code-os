# Getting Started

## Requirements

- Python 3.9+
- [Claude Code CLI](https://claude.ai/code) installed and authenticated
- Git

## Installation

```bash
git clone https://github.com/your-github-username/rlm-claude-code-os.git
cd rlm-claude-code-os
python install.py
```

The installer copies:
- `orchestration/` scripts to `~/.claude/orchestration/`
- `skills/` to `~/.claude/skills/`
- `CLAUDE.md` to `~/.claude/CLAUDE.md` (only if not already present)

## Verify Installation

```bash
python ~/.claude/orchestration/skill-router.py "set up CI/CD pipeline"
```

You should see JSON output with `direct` and `potential` skill matches.

## Merge CLAUDE.md

If you already have a `~/.claude/CLAUDE.md`, do NOT overwrite it automatically.
Instead, copy the relevant sections from `CLAUDE.md` in this repo into yours.

Key sections to add:
- `## Harness Discipline` - always-on rules
- `## Global orchestration policy` - model routing
- `## Skill Auto-Routing` - automatic skill selection

## First Run

After install, open a Claude Code session and ask it to route a task:

```
Route this task: analyze the architecture of my project
```

Claude should print:
```
ROUTE: sonnet-engineer | COST_TIER: medium | WHY: ...
PATTERN: Fanout & Synthesize | WHY: ...
```

If you see these lines, the harness is active.

## Directory Structure After Install

```
~/.claude/
├── CLAUDE.md                  <- main harness config
├── orchestration/
│   ├── skill-router.py        <- find the right skill for any task
│   ├── skill-register.py      <- register new skills
│   ├── skill-evolve.py        <- record lessons learned
│   ├── skill-usage.py         <- track usage stats
│   ├── audit.py               <- health check
│   ├── REGISTRY.json          <- skill database
│   ├── ROUTER_REGISTRY.md     <- tool routing table
│   └── ROUTER_POLICY.md       <- routing logic
└── skills/
    ├── graphify/
    ├── incoming-intel/
    ├── content-loop/
    └── ... (20 core skills)
```

## Adding New Skills

```bash
# Create skill directory
mkdir -p ~/.claude/skills/my-skill
cp templates/SKILL_TEMPLATE.md ~/.claude/skills/my-skill/SKILL.md

# Edit SKILL.md with your skill's methodology

# Register it
python ~/.claude/orchestration/skill-register.py ~/.claude/skills/my-skill/SKILL.md
```

## Running the Skill Router

```bash
# Find relevant skills for a task
python ~/.claude/orchestration/skill-router.py "write marketing copy for a product launch"

# Run health check
python ~/.claude/orchestration/audit.py
```
