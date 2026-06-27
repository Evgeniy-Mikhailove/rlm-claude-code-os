---
name: claude-subagents-library
description: Catalog of 131+ production-ready Claude Code subagents in 10 categories. Use when you need a specialized subagent for a specific domain (security, infrastructure, data/AI, business, meta-orchestration). Provides YAML-format definitions, model routing (Opus/Sonnet/Haiku), and installation patterns. Source: VoltAgent/awesome-claude-code-subagents.
id: claude-subagents-library
runtime: claude-only
canonical_path: ~/.claude/skills/claude-subagents-library/SKILL.md
updated: 2026-05-18
tags: [subagents, catalog, orchestration, agents, library]
source: VoltAgent/awesome-claude-code-subagents (MIT)
---

# Claude Subagents Library

131+ specialized subagents. Each isolates context and encodes domain expertise.

## Subagent Format

```yaml
---
name: subagent-name
description: When to invoke this agent (trigger contexts)
tools: Read, Write, Edit, Bash, Glob, Grep
model: sonnet  # opus | sonnet | haiku
---

# Role and expertise description
## Capabilities
## Workflow
## Communication Protocol
```

## Installation

```bash
# Per-project (team shared)
mkdir -p .claude/agents/
# copy .md file → .claude/agents/

# Global (all projects)
mkdir -p ~/.claude/agents/
# copy .md file → ~/.claude/agents/

# Interactive installer
./install-agents.sh
```

## The 10 Categories

### 01. Core Development (11 agents)
Core architecture and framework specialists.

Top picks:
- `fullstack-developer` — Full-stack feature implementation
- `api-designer` — Contract-first API design
- `microservices-architect` — Service decomposition and boundaries
- `websocket-engineer` — Real-time communication patterns

### 02. Language Specialists (31 agents)
Language-specific experts with deep framework knowledge.

Top picks:
- `python-pro` — Python, FastAPI, async patterns
- `typescript-pro` — TS advanced types, strict mode
- `golang-pro` — Go concurrency, interfaces
- `rust-engineer` — Memory safety, zero-cost abstractions

### 03. Infrastructure (16 agents)
DevOps, cloud, deployment, networking.

Top picks:
- `devops-engineer` — CI/CD, deployment pipelines
- `kubernetes-specialist` — K8s orchestration
- `terraform-engineer` — IaC, cloud provisioning
- `sre-engineer` — Reliability, SLOs, incident response

### 04. Quality & Security (16 agents)
Testing, security audits, compliance.

Top picks:
- `security-auditor` — OWASP, threat modeling
- `penetration-tester` — Authorized security testing
- `performance-engineer` — Profiling, load testing
- `chaos-engineer` — Failure injection, resilience

### 05. Data & AI (13 agents)
ML, data engineering, LLM architecture.

Top picks:
- `ai-engineer` — LLM integration, prompt engineering
- `llm-architect` — RAG, fine-tuning, inference serving
- `mlops-engineer` — ML pipelines, model deployment
- `data-engineer` — ETL, data modeling, warehousing

### 06. Developer Experience (14 agents)
Tooling, documentation, DX optimization.

Top picks:
- `documentation-engineer` — API docs, READMEs
- `git-workflow-manager` — Branch strategy, PR flows
- `legacy-modernizer` — Strangler fig, incremental migration
- `mcp-developer` — MCP server implementation

### 07. Specialized Domains (13 agents)
Industry-specific expertise.

Top picks:
- `fintech-engineer` — Payments, compliance, financial systems
- `blockchain-developer` — Smart contracts, Web3
- `healthcare-admin` — HIPAA-aware development
- `embedded-systems` — Low-level, real-time constraints

### 08. Business & Product (12 agents)
Product management, business analysis, legal.

Top picks:
- `product-manager` — Feature prioritization, roadmaps
- `business-analyst` — Requirements, process modeling
- `ux-researcher` — User research, usability

### 09. Meta & Orchestration (13 agents) ← Most valuable for our stack

Top picks:
- `workflow-orchestrator` — Multi-agent coordination
- `multi-agent-coordinator` — Task distribution across agents
- `context-manager` — Context window management
- `task-distributor` — Automatic routing to specialized agents
- `error-coordinator` — Cross-agent error handling

### 10. Research & Analysis (8 agents)
Research, trend analysis, competitive intelligence.

Top picks:
- `research-analyst` — Structured research methodology
- `competitive-analyst` — Market analysis, positioning
- `trend-analyst` — Emerging technology tracking

## Priority Subagents for Our Stack

Given User's focus on n8n + AI automation + Telegram:

| Priority | Subagent | Why |
|---|---|---|
| HIGH | `workflow-orchestrator` | Core to multi-agent builds |
| HIGH | `task-distributor` | Auto-routing pattern we need |
| HIGH | `mcp-developer` | MCP server building |
| HIGH | `ai-engineer` | LLM integration work |
| MEDIUM | `security-auditor` | Before any deploy |
| MEDIUM | `api-designer` | Contract-first APIs |

## Upstream

Full catalog: https://github.com/VoltAgent/awesome-claude-code-subagents
