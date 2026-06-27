![Mersi OS - Claude Code Operating System](assets/hero.png)

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-green.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-blueviolet.svg)](#)
[![Skills](https://img.shields.io/badge/Skills-20_core-orange.svg)](#skills)

# Mersi OS — Claude Code Operating System

**Stop losing context. Stop re-explaining your methodology. Stop routing tasks manually.**

Mersi OS is a complete operating system layer for Claude Code — a skill library, routing engine, harness ruleset, and RLM-based memory architecture that makes every Claude session start smart and stay sharp.

---

## The Problem

You open a Claude Code session. You explain what kind of work you do. You explain your coding standards. You explain which tools to use. You explain how to handle large files. 

Then the session gets long. Claude starts degrading. You open a new session. Repeat everything.

Meanwhile:
- No skill survives to the next session
- Context bloat kills reasoning quality after 20+ messages
- RAG-style approaches search but don't think
- You're the only memory the system has

---

## After Mersi OS

```bash
git clone https://github.com/your-github-username/rlm-claude-code-os.git
cd rlm-claude-code-os
python install.py
```

Now every Claude session:
- Routes your task to the right methodology automatically
- Applies the right workflow pattern (Fanout, Loop, Adversarial)
- Uses the RLM principle for large data - sub-agents with fresh context, not one bloated session
- Knows when to use Haiku, Sonnet, Opus, or Fable
- Enforces completion proof before calling anything "done"
- Keeps skills alive and evolving with every use

---

## Quick Start

```bash
# 1. Clone and install
git clone https://github.com/your-github-username/rlm-claude-code-os.git
cd rlm-claude-code-os
python install.py

# 2. Test the skill router
python ~/.claude/orchestration/skill-router.py "set up CI/CD pipeline"

# 3. Run health check
python ~/.claude/orchestration/audit.py

# 4. Open Claude Code and work normally
# The harness activates automatically from CLAUDE.md
```

---

## What's Inside

### Harness (CLAUDE.md)

7 always-on rules that apply to every session without announcement:

| Rule | What it enforces |
|------|-----------------|
| Anti-Context-Rot | Splits work into sub-agents before context degrades (>20 messages) |
| Adversarial Verification | Critical deliverables reviewed by a separate blind agent |
| Workflow Pattern Selection | Fanout / Loop / Adversarial / Tournament chosen before starting |
| Completion Proof | Never "done" without test output, diff, or server response |
| Loop Protocol | Self-correcting loops: score 0-100, rewrite weaknesses, stop at 95% |
| CLI-First Integration | gh/git/curl before MCP (zero context overhead) |
| **Data-Outside (RLM)** | Metadata first, recurse with fresh sub-agents, aggregate at the end |

### RLM Principle (Rule #7)

Based on MIT research: the same GPT-5 model goes from **F1=0.1% to F1=58%** on complex reasoning tasks when data is served through RLM instead of direct context injection.

```
Traditional:                    RLM (Mersi OS):
Read file 1 → context          Read metadata (VAULT_INDEX, graphify)
Read file 2 → context          Sub-agent (clean head) on file 1
Read file 3 → context          Sub-agent (clean head) on file 2
Context bloated → degraded     Sub-agent (clean head) on file 3
                               Aggregator → final clean output
```

Trigger: any task with >3 files. No setup needed - it's a behavioral rule, not infrastructure.

### Skill Router

```bash
python ~/.claude/orchestration/skill-router.py "analyze competitor pricing strategy"
```

Output:
```json
{
  "direct": ["market-researcher", "competitive-ads-extractor", "brainstorming"],
  "potential": ["copywriting", "content-marketer"],
  "cybersecurity": []
}
```

Searches 20 skills by keyword, synonym expansion, tags, and description. Returns top matches in milliseconds. Used automatically by Claude from CLAUDE.md.

### Skill Lifecycle

Skills grow smarter with every use:

```bash
# After a skill worked but needed adjustment:
python ~/.claude/orchestration/skill-evolve.py learn github-publish \
  "Hero image prompt too generic" \
  "Added brand color palette and platform-specific suffixes"

# Lesson is appended to SKILL.md automatically
# Next time anyone uses the skill, they get the fix
```

### 20 Core Skills

| Category | Skills |
|----------|--------|
| Knowledge Graph | `graphify`, `graph-query` |
| Agent Orchestration | `agentic-orchestration`, `agent-development`, `agent-memory-systems`, `claude-subagents-library` |
| Quality Loops | `content-loop`, `loop-build`, `verification-before-completion` |
| Context Management | `context-engineering`, `session-context-mastery`, `memory-search` |
| Code Quality | `code-review`, `systematic-debugging` |
| Publishing | `github-publish`, `readme-generator` |
| Workflow | `incoming-intel`, `task-intake`, `hook-automation-patterns` |
| Meta | `skill-creator`, `claude-md-writer` |

---

## Model Routing

The harness routes every task to the cheapest viable executor:

```
Haiku     → classification, tagging, routing, validation
Gemini    → summarization, drafting, broad reading
OpenAI    → focused coding, tests, patches
Sonnet    → engineering, multi-file, debugging (default)
Fable     → creative, narrative, storytelling
Opus      → architecture, security, risky migrations only
```

You don't configure this. It applies automatically from CLAUDE.md.

---

## Project Structure

```
rlm-claude-code-os/
├── orchestration/          <- Python scripts (router, register, evolve, audit)
├── skills/                 <- 20 core skill methodologies
│   ├── graphify/
│   ├── incoming-intel/
│   ├── content-loop/
│   └── ...
├── docs/
│   ├── getting-started.md  <- setup guide
│   └── architecture.md     <- how it all fits together
├── templates/
│   └── SKILL_TEMPLATE.md   <- create your own skills
├── CLAUDE.md               <- the harness (goes to ~/.claude/CLAUDE.md)
├── install.py              <- one-command setup
└── CONTRIBUTING.md         <- how to add skills
```

---

## FAQ

**Do I need to change how I use Claude Code?**
No. Install once, work normally. The harness activates from CLAUDE.md automatically.

**Will this work with my existing CLAUDE.md?**
Yes. If you have one, copy the sections from our CLAUDE.md that you want. See `docs/getting-started.md`.

**Does this require any external services or APIs?**
No. Core orchestration scripts use Python standard library only. Some skills reference optional tools (graphify, n8n) but these are opt-in.

**What is graphify?**
A knowledge graph tool that indexes your project files into a NetworkX graph. Enables zero-token-overhead search: `graphify query "topic"` returns relevant files without loading them into context.

**Can I add my own skills?**
Yes. Copy `templates/SKILL_TEMPLATE.md`, fill it in, register with `skill-register.py`. See `CONTRIBUTING.md`.

**What's the RLM principle and why does it matter?**
MIT research showed that models reason 500x better when data stays outside context and is accessed programmatically via sub-agents with fresh context. Rule #7 in the harness encodes this behavior. No setup - it's a Claude behavioral rule.

---

## License

Apache 2.0 — see [LICENSE](LICENSE)

---

*Built with Claude Code. Evolved through daily use.*
