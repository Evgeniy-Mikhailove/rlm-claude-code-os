---
name: agentic-orchestration
description: Multi-agent orchestration patterns for Claude Code. Use when a task can be parallelized across subagents, when implementing Command→Agent→Skill dispatch, or when coordinating concurrent work streams. Covers parallel agent dispatch, git worktree isolation, cross-model routing, and wave execution. From Boris Cherny (Anthropic) and obra/superpowers.
id: agentic-orchestration
runtime: claude-only
canonical_path: ~/.claude/skills/agentic-orchestration/SKILL.md
updated: 2026-05-18
tags: [orchestration, multi-agent, parallel, subagents, coordination, dispatch]
source: shanraisshan/claude-code-best-practice + obra/superpowers
---

# Agentic Orchestration

Patterns for parallel multi-agent execution. Faster delivery, isolated contexts, clean results.

## Three-Tier Dispatch

```
Command (/slash-cmd)
  → Agent (subagent spawned with scoped role + context)
    → Skill (SKILL.md injected into agent context)
```

Each tier has a clear contract:
- **Command**: user-facing entry point, minimal logic
- **Agent**: isolated execution, scoped context, returns conclusion only
- **Skill**: reusable methodology loaded into agent context

## Parallel Wave Execution

Split independent work streams into concurrent waves:

```
Wave 1 (parallel — all at once):
  Agent A → analyze source 1
  Agent B → analyze source 2
  Agent C → analyze source 3

Wave 2 (depends on Wave 1):
  Main agent → synthesize A+B+C conclusions
```

Rules:
- Each agent gets ONLY the context it needs — not the full codebase
- Each agent returns ONLY the conclusion — not the reasoning trail
- Main loop stays 30-40% full by delegating intermediate work
- One atomic commit per agent task — clean git history

## Dispatching Agents in Claude Code

Golden Rule: All related operations in ONE message.

```
// Single message, multiple parallel Agent calls:
Agent({ task: "analyze X", run_in_background: true, name: "agent-x" })
Agent({ task: "analyze Y", run_in_background: true, name: "agent-y" })
Agent({ task: "analyze Z", run_in_background: true, name: "agent-z" })
// Wait for all 3 completions, then synthesize in next message
```

Never send a follow-up message for something that could be in the first.

## Git Worktree Isolation

For agents working in parallel on the same repo without conflicts:

```bash
# Create isolated workspace for agent
git worktree add .worktrees/feature-X feature-X

# Agent works in isolation at .worktrees/feature-X
# No conflict with main working tree

# Merge when done
git worktree remove .worktrees/feature-X
```

Benefits:
- Multiple agents work concurrently on same repo
- No context pollution between work streams
- Each worktree = independent working directory + branch

## Cross-Model Routing

Route tasks to the cheapest model that can handle them:

| Task type | Route to | Latency |
|---|---|---|
| Simple transforms, extraction | Agent Booster (no LLM) | <1ms |
| Summarization, broad reading, drafting | Gemini worker | ~1s |
| Focused coding, tests, patches | OpenAI worker | ~2s |
| Complex reasoning, debugging | Claude Sonnet | ~3s |
| Architecture, security, risky migrations | Claude Opus | ~5s |

**Escalate only once per level if lower tier returns error/unavailable.**

## Two-Stage Review Gate (Superpowers Pattern)

Before merging any subagent output:

Stage 1 — Spec compliance:
- Does output match the original spec?
- Are success criteria met?

Stage 2 — Code quality:
- Is the code clean and surgical?
- No unintended scope creep?

Both stages must pass before integration.

## Observer Loop Prevention

When agents spawn sub-agents, prevent infinite re-entrancy:

1. Each agent has a unique ID and scoped task
2. Agent never re-spawns itself for the same task
3. Max nesting depth: 3 levels
4. Main loop monitors for duplicate task IDs

## Anti-Patterns

- **Fat agent context**: giving agent full codebase when it needs 2 files
- **Chatty agents**: returning reasoning trail instead of conclusion
- **Sequential when parallel**: doing A then B when they're independent
- **Skipping two-stage review**: integrating output without spec+quality check
- **Single-wave everything**: not splitting independent streams
