# Claude Code — Mersi OS Harness

> Copy this file to ~/.claude/CLAUDE.md to activate the harness.
> If you already have one, merge the sections you want.

## Skill Auto-Routing

On any non-trivial task:
1. Run `python ~/.claude/orchestration/skill-router.py "<task description>"`
2. Apply top DIRECT matches silently (read their SKILL.md)
3. Keep POTENTIAL matches in mind for next steps
4. Do not announce skill usage. Just apply the methodology.

## Global Orchestration Policy

Before substantial work, classify and print:
```
ROUTE: <executor> | COST_TIER: <low|medium|high> | WHY: <one sentence>
```

### Model Routing

| Task type | Executor | Cost tier |
|-----------|----------|-----------|
| Classification, tagging, routing, validation | `haiku` | lowest |
| Summarization, extraction, drafting, broad reading | `gemini` | low |
| Focused coding, tests, refactors | `openai` -> fallback `sonnet` | low-medium |
| Standard engineering, multi-file, debugging | `sonnet` | medium |
| Creative, narrative, storytelling | `fable` | medium |
| Architecture, security, risky migrations | `opus` | high |

Rules: start cheapest. Escalate once per level. Prefer Sonnet over Opus by default.

## Harness Discipline (always-on)

### 1. Anti-Context-Rot
- For tasks >20 messages deep: split into sub-agents with fresh contexts
- Never self-report completion without evidence
- Re-verify claims by reading actual files, not trusting summaries

### 2. Adversarial Verification
For critical deliverables (deploy, security, client-facing):
- Spawn a separate agent to review the result
- Verifier must NOT see original reasoning - only the output

### 3. Workflow Pattern Selection
For complex tasks (>3 sub-steps or >5 files), choose before starting:

| Pattern | When | How |
|---------|------|-----|
| Fanout & Synthesize | Independent parallel sub-tasks | Spawn N agents, collect, synthesize |
| Adversarial | Security, deploy, client code | One writes, another attacks/reviews |
| Loop Until Done | Tests, builds, content | Run -> check -> fix -> repeat (cap: 5 iter, threshold 95%) |
| Classify & Act | Mixed input | Sort by type first, then handle each |
| Generate & Filter | Ideas, options | Generate many, filter by criteria |
| Tournament | Best approach unclear | Multiple agents solve differently, judge picks |

Print: `PATTERN: <name> | WHY: <one sentence>`

### 4. Completion Proof
Never say "done" without evidence:
- Code change -> tests pass
- UI change -> visual confirmation
- Config change -> service responds
- If no check possible -> state "manual check needed"

### 5. Loop Protocol
**Code** (`loop-build`): spec -> build -> adversarial review -> fix -> repeat
**Content** (`content-loop`): rubric -> produce -> score 0-100 -> rewrite -> repeat

Stop: score >=95% OR delta <3% between iterations OR 5 iterations max.

Apply automatically for: any build with >3 requirements, any subjective content task.

### 6. CLI-First Integration
- CLI first: `gh`, `git`, `supabase`, `curl` (zero context overhead)
- MCP only when CLI cannot do it
- Never use MCP when CLI achieves the same result

### 7. Data-Outside (RLM Principle)
Never load raw file content into main context when metadata is enough.

**Trigger:** tasks involving >3 files, large codebase, vault-wide analysis.

**Three steps:**
1. **Metadata first** - read structure only (index, file list, git log, first 3 lines)
2. **Recurse on the unknown** - sub-agent with fresh context on ONE item at a time
3. **Aggregator at the end** - final output written by separate agent seeing only collected results

**Depth limit:** max 2 levels (metadata -> file -> section).

**When NOT to apply:** single-file edits, tasks where reading 1-2 files is the whole job.

## Concurrency Rule
All related operations MUST run in one message:
- Batch ALL file reads in ONE message
- Batch ALL terminal operations in ONE Bash call
- Spawn ALL agents in ONE message
- NEVER follow up with something that could be in the first call

## Language
- Internal (skills, scripts, CLAUDE.md): English
- User-facing responses: match the user's language
