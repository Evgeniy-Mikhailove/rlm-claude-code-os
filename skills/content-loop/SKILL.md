---
name: content-loop
description: "Self-improving content loop with rubric scoring. Model writes rubric -> scores 0-100 -> finds weaknesses -> rewrites -> repeats until score >= 95 or plateau. For text, posts, plans, scripts - any content task."
triggers:
  - "content loop"
  - "петля контента"
  - "докрути текст"
  - "polish content"
  - "improve until good"
  - "оцени и перепиши"
  - "rubric loop"
  - "доведи до идеала"
id: content-loop
runtime: claude-only
canonical_path: ~/.claude/skills/content-loop/SKILL.md
updated: 2026-06-23
tags: [loop, content, rubric, quality, writing, scoring]
group: content
---

# Content Loop - Rubric-Scored Self-Improvement Cycle

> Inspired by: MAMA MOZG "Petlya" methodology (Track 2), adapted with structured rubric generation and plateau detection.

## Core Idea

For any content task: first generate a scoring rubric specific to THIS task, then produce -> score -> identify weaknesses -> rewrite -> repeat until quality ceiling reached. The rubric prevents blind "make it better" edits.

## When to Use

- Blog posts, social media content, newsletters
- Sales copy, offers, landing page text
- Plans, strategies, proposals
- Scripts (video, podcast, reels)
- Any text where "good enough" has a measurable standard

**Skip for:** code (use `loop-build`), simple messages, translations, data extraction.

## Best Applied By

| Agent/Skill | Why |
|---|---|
| `copywriting` | Sales copy, offers - rubric catches weak CTAs and unclear value props |
| `social-media-multi` | Multi-platform posts - rubric per platform ensures format compliance |
| `content-marketer` | Campaigns, editorial - rubric validates strategy alignment |
| `carousel-creator` | Slide-by-slide rubric catches flow breaks |
| `ai-news-to-social` | News-to-post pipeline - rubric ensures accuracy + engagement |
| `gemini-worker` | Cheap first drafts, then Sonnet scores and rewrites |

## The Loop Protocol

```
PHASE 0: RUBRIC GENERATION (critical - do NOT skip)
  Analyze the specific task
  Write 5-8 scoring criteria, each weighted
  Total must equal 100 points
  Criteria must be MEASURABLE, not vague

PHASE 1: PRODUCE
  Create first version of the content
  Apply all known style guides and constraints

PHASE 2: SCORE
  Score each rubric criterion 0-N (where N is its weight)
  Sum total (0-100)
  List TOP 3 weakest criteria with specific reasons

PHASE 3: REWRITE
  Fix the top 3 weaknesses
  Preserve what scored well (don't regress)
  Return to PHASE 2

STOP CONDITIONS (any triggers exit):
  - Total score >= 95
  - Score delta < 3 points between iterations (plateau)
  - 5 iterations reached (hard cap)
  - All criteria score >= 80% of their max weight
```

## Rubric Generation Rules

The rubric is task-specific. Examples:

### For a Telegram post (AI Exoskelet style):
```
RUBRIC: TG Post
1. Hook strength (first line grabs attention)     - /20
2. Value density (useful info per sentence)        - /20
3. Readability (short paragraphs, clear language)  - /15
4. Voice match (matches channel tone/style)        - /15
5. CTA clarity (clear next step for reader)        - /10
6. Format compliance (length, emoji, structure)    - /10
7. Originality (not generic AI-sounding)           - /10
TOTAL: /100
```

### For a sales offer:
```
RUBRIC: Sales Offer
1. Problem articulation (reader feels understood)  - /20
2. Solution clarity (what exactly they get)        - /20
3. Proof/credibility (why believe you)             - /15
4. Urgency (reason to act now, not manipulative)   - /15
5. Price framing (value > cost perception)         - /15
6. CTA specificity (exact next step)               - /10
7. Objection handling (preempts "but...")           - /5
TOTAL: /100
```

### For a strategy document:
```
RUBRIC: Strategy Doc
1. Goal clarity (measurable, time-bound)           - /20
2. Current state analysis (honest, data-backed)    - /20
3. Action steps (specific, assignable, sequenced)  - /20
4. Risk identification (what could go wrong)       - /15
5. Resource requirements (realistic)               - /10
6. Success metrics (how to know it worked)         - /10
7. Brevity (no filler, every paragraph earns stay) - /5
TOTAL: /100
```

## Output Format

After each iteration, report inline:

```
ITERATION N | SCORE: X/100 (+delta from prev)
  Weakest: [criterion] (Y/max) - reason
  Weakest: [criterion] (Y/max) - reason
  Rewriting focused on: [what specifically changes]
```

After loop completion:

```
CONTENT-LOOP COMPLETE
  Task: <brief description>
  Iterations: N/5
  Score trajectory: 62 -> 78 -> 89 -> 95
  Final score: 95/100
  Status: PASSED / PLATEAU / MAX_ITERATIONS
  Rubric: <inline or reference>
```

Then present the final content.

## Two-Agent Variant (for critical content)

For high-stakes content (client-facing, public posts):

1. **Writer agent** produces and rewrites
2. **Critic agent** (separate, blind) scores using the rubric

This eliminates self-scoring bias. The critic only sees the rubric and the content - never the writer's reasoning.

Use when: content goes to clients, public channels, or represents the brand.
Skip when: internal drafts, brainstorming, low-stakes.

## Integration with Voice Profile

When content is written "from Zhenya's voice" (messages, posts):
- Add criterion: "Voice match - per DIGITAL_VOICE_PROFILE.md" with weight /15
- Reference: `~/vault\02-Проекты\Продажи-Зерокодер\DIGITAL_VOICE_PROFILE.md`

## Anti-Patterns

- **Vague rubric criteria**: "good writing" is not measurable. "Hook grabs attention in first line" is.
- **Rewriting everything each iteration**: only fix the weakest 2-3 criteria. Preserve strengths.
- **Chasing 100/100**: perfection is the enemy. 95 is the threshold. If score plateaus at 92 and the remaining gaps are stylistic - stop.
- **Same-agent scoring for critical content**: use two-agent variant. Self-scoring has ~10-15% inflation.
