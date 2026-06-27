---
name: github-publish
description: "Publish and update GitHub repositories for maximum discoverability — security sanitization, README storytelling, directory structure, social proof, promotion strategy. Use when: publish to github, update repo, push changes, create release, github profile, open source, охваты, продвижение."
domain: development
subdomain: devops
tags:
- github
- publish
- release
- open-source
- security
- sanitization
- discoverability
- promotion
version: '2.0'
license: Apache-2.0
---

# GitHub Publish

Publish local work to GitHub for maximum reach — security-first, discoverability-optimized, human-written.

## When to Use

- Publishing a new project as a public repository
- Syncing local improvements to an existing public repo
- Optimizing an existing repo for more stars and visibility
- Creating releases with changelogs
- Any time local work needs to go public

---

## PART 1 — SECURITY (run before EVERY publish)

### Step 1 — Scan for secrets

```bash
grep -rE "(api[_-]?key|token|secret|password|bearer|jwt|ghp_|gho_|sk-|AKIA)" . --include="*.py" --include="*.md" --include="*.json" --include="*.yaml" --include="*.yml" --include="*.env" --include="*.toml"
```

### Step 2 — Scan for personal data

```bash
grep -rEi "(your-real-username|your-email|localhost:[0-9]+|192\.168\.|10\.0\.|172\.1[6-9]\.|chat_id|credential)" . --include="*.py" --include="*.md" --include="*.json"
```

### Step 3 — Scan for hardcoded paths

```bash
grep -rE "(C:\\\\Users|/home/|/Users/|F:\\\\)" . --include="*.py" --include="*.md" --include="*.json"
```

### Step 4 — Check .gitignore covers

```
.env, .env.*, *.log, config.json, credentials.*, *.key, *.pem, __pycache__/, node_modules/
```

### Step 5 — Review staged files

```bash
git diff --cached --name-only
```

All 5 steps must pass. Zero exceptions.

---

## PART 2 — DIRECTORY STRUCTURE (what top repos look like)

Standard layout that signals quality:

```
project/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug-report.yml          ← structured bug reports
│   │   └── feature-request.yml     ← structured feature requests
│   └── FUNDING.yml                 ← sponsor links
├── assets/
│   └── hero.png                    ← banner image for README
├── docs/
│   ├── getting-started.md          ← detailed setup guide
│   └── architecture.md             ← how it works internally
├── examples/
│   ├── basic/                      ← minimal working example
│   └── advanced/                   ← real-world use case
├── src/ or scripts/                ← actual code
├── tests/                          ← even minimal tests signal quality
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md                       ← the star of the show
└── CHANGELOG.md                    ← what changed per version
```

Key observations from top repos (50K-200K+ stars):
- `.github/ISSUE_TEMPLATE/` — structured templates get more quality contributions
- `.github/FUNDING.yml` — enables "Sponsor" button on repo
- `assets/hero.png` — visual banner is the first thing people see
- `docs/` — separates deep docs from README (keep README scannable)
- `examples/` with REAL working examples, not pseudocode

---

## PART 3 — README THAT CONVERTS (the 80% factor)

README is the landing page. Most people decide to star or leave within 10 seconds. Structure for scanning, not reading.

### The Formula (in order)

```
1. HERO IMAGE          ← visual hook, 1200x630px, clean design
2. BADGES ROW          ← social proof: stars, license, language, downloads
3. ONE-LINE HOOK       ← what it does in one sentence (under 15 words)
4. THE PROBLEM         ← 2-3 sentences: pain point the reader recognizes
5. BEFORE/AFTER or GIF ← show the "aha moment" visually
6. QUICK START         ← 3-4 commands, copy-paste ready
7. FEATURE TABLE       ← what's inside, scannable
8. REAL TERMINAL OUTPUT← not pseudocode, actual output they'll see
9. ARCHITECTURE        ← ASCII diagram or Excalidraw embed
10. CONFIGURATION      ← how to customize
11. FAQ                ← objections answered
12. LICENSE            ← one line
```

### Hero Image

Every top repo has one. Creates visual identity and gets used when shared on social media. Recommended: 1200x630px, dark or light theme, tool name + one-line description + key visual.

Can be created with: Canva, Figma, or even a well-styled HTML screenshot.

```markdown
![Project Name — one-line description](assets/hero.png)
```

### Badges That Matter

```markdown
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-green.svg)](https://python.org)
[![Stars](https://img.shields.io/github/stars/owner/repo?style=social)](https://github.com/owner/repo)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-blueviolet.svg)](#)
```

Stars badge creates social proof loop: more stars → badge looks better → more stars.

### The Hook — One Sentence

Bad: "A comprehensive framework for managing and orchestrating AI skill workflows"
Good: "Find the right skill in 800+ without scrolling through INDEX.md"

Rules:
- Under 15 words
- Names the pain point
- No jargon unless your audience lives in that jargon

### The Problem Section (Storytelling)

Don't list features. Tell the reader's story:

```markdown
## The Problem

You install 20 skills. Then 50. Then someone publishes a pack of 754
cybersecurity skills and you grab those too.

Now you have 800+ skills and three problems:
1. **You can't find them.** Half are registered but never categorized.
2. **You don't know what works.** No usage data, no feedback loop.
3. **Skills rot.** That API changed. That library got deprecated. Nobody recorded the fix.
```

This is not a feature list. It's a mirror — the reader thinks "that's exactly my problem."

### Show, Don't Tell

Before/After comparison or GIF of the tool running:

```markdown
## Before
Scroll through 138 skills in INDEX.md, guess which one fits, hope it works.

## After
$ python skill_router.py "set up CI/CD with Docker"
→ 5 direct matches, 5 potential next steps, in 0.2 seconds
```

A 15-second GIF of terminal output is worth 1000 words of documentation.

### Quick Start — Copy-Paste Ready

```markdown
## Quick Start

git clone https://github.com/owner/repo.git
cd repo
python install.py
python skill_router.py "your task here"
```

3-4 lines maximum. No "first install Python, then configure your environment, then..." — that goes in `docs/getting-started.md`.

---

## PART 4 — DISCOVERABILITY LEVERS

### Topics (GitHub's SEO)

Most important discovery mechanism. People browse topics on GitHub Explore.

```bash
gh repo edit owner/repo \
  --add-topic claude-code \
  --add-topic ai-tools \
  --add-topic ai-agents \
  --add-topic developer-tools \
  --add-topic python \
  --add-topic prompt-engineering \
  --add-topic automation \
  --add-topic cli-tools \
  --add-topic knowledge-management \
  --add-topic obsidian
```

Rules:
- 10-15 topics (sweet spot)
- Mix: technology + domain + platform + use-case
- Include the platform name: `claude-code`, `cursor`, `codex`
- Include broad terms people search: `ai-tools`, `developer-tools`

### Description (120 chars)

GitHub truncates at ~120 chars in search results. Front-load the value.

Bad: "A collection of tools and utilities for various development tasks"
Good: "Manage 800+ Claude Code skills — auto-categorize, route by task, track usage, evolve with lessons learned"

### GitHub Discussions

Enable Discussions for community building:

```bash
gh repo edit owner/repo --enable-discussions
```

Categories to create: General, Ideas, Q&A, Show and Tell. This signals active community and keeps issues clean.

### Issue Templates

Create `.github/ISSUE_TEMPLATE/bug-report.yml`:

```yaml
name: Bug Report
description: Something isn't working
labels: ["bug"]
body:
  - type: textarea
    id: description
    attributes:
      label: What happened?
    validations:
      required: true
  - type: textarea
    id: expected
    attributes:
      label: What did you expect?
  - type: textarea
    id: reproduce
    attributes:
      label: Steps to reproduce
  - type: input
    id: os
    attributes:
      label: Operating system
      placeholder: "Windows 11 / macOS 15 / Ubuntu 24"
```

### Sponsors / Funding

Create `.github/FUNDING.yml`:

```yaml
github: your-username
# custom: ["https://buymeacoffee.com/you"]
```

This adds a "Sponsor" button to your repo — even if nobody sponsors, it signals this is a serious project.

---

## PART 5 — PROMOTION (getting the first 100 stars)

Stars don't come from GitHub alone. You need to tell people the repo exists.

### Launch Checklist

1. **Reddit** — post in relevant subreddits with a genuine "I built this" story:
   - r/ClaudeAI (280K+ members)
   - r/ChatGPTCoding (170K+)
   - r/LocalLLaMA (350K+)
   - r/artificial (800K+)
   - Format: "I was drowning in 800 skills, so I built a lifecycle manager. Here's how it works."

2. **Hacker News** — "Show HN: Tool Name — one-line description"
   - Post at 6-8 AM US Eastern (peak traffic)
   - Title under 80 chars
   - Comment immediately with the backstory

3. **Twitter/X** — thread format:
   - Tweet 1: Problem + solution in 280 chars + screenshot/GIF
   - Tweet 2-4: Key features with visuals
   - Tweet 5: Link to repo
   - Tag relevant accounts (@AnthropicAI, @ClaudeCode community)

4. **Dev.to / Medium** — write a "How I..." article linking to the repo

5. **Telegram channels** — post in AI/developer communities

6. **Awesome lists** — submit PR to relevant awesome-* repos:
   - awesome-claude-code
   - awesome-claude-skills
   - awesome-developer-tools

### The Post Formula (Reddit/HN)

```
TITLE: I built [tool] because [real problem I had]

BODY:
- The story (2-3 paragraphs, first person, honest)
- What it does (3 bullets, not 10)  
- One screenshot or GIF
- Link to repo
- "Feedback welcome" (invites engagement)
```

Never: "Check out my amazing tool!" (gets downvoted)
Always: "I had this problem, here's what I built to solve it" (gets upvoted)

---

## PART 6 — MAINTAINING MOMENTUM

### Regular updates signal life

- Commit at least monthly — repos with recent commits rank higher in search
- Create releases for significant changes (even minor ones: v1.0.1, v1.1.0)
- Respond to issues within 48 hours (even just "thanks, looking into it")
- Keep CHANGELOG.md updated

### README freshness

Update stats quarterly:
- "Manages 800+ skills" → "Manages 1200+ skills" (when true)
- Add "Used by" section when people adopt it
- Add testimonials or quotes from issues/discussions

### Cross-pollination

Link repos to each other. If you have 3-4 public repos, each README should mention the others:

```markdown
## Related Projects
- [skill-lifecycle](link) — manage your skill library
- [other-project](link) — description
```

This creates an internal network — visitors to one repo discover the others.

---

## PART 7 — COMMON MISTAKES

| Mistake | Fix |
|---------|-----|
| README starts with "This is a..." | Start with the problem or a hook |
| No visual content | Add hero image, GIF, or screenshot |
| Generic description | Be specific: what, how many, for whom |
| Too many features listed | Show 3 best features, link to docs for the rest |
| No examples | Add `examples/` with working, copy-paste-ready code |
| Published and forgotten | Monthly commits, respond to issues, update stats |
| AI-generated README | Rewrite in first person with real experience |
| No Quick Start | First 3-4 commands must be visible without scrolling |
| Topics missing or generic | 10-15 specific topics mixing tech + domain |
| No release | Create v1.0.0 even if it's the first commit |

---

## gh Commands Reference

```bash
# Repos
gh repo create name --public --description "desc" --source . --push
gh repo edit owner/repo --description "new desc"
gh repo edit owner/repo --add-topic topic
gh repo edit owner/repo --enable-discussions
gh repo view owner/repo --web

# Releases
gh release create v1.0.0 --title "Title" --notes "Notes"
gh release list

# Issues & PRs
gh issue create --title "Title" --body "Body"
gh pr create --title "Title" --body "Body"

# Profile
gh api user --jq '.bio'
```

## License Selection Guide

| License | Use when |
|---------|----------|
| MIT | Small tools, maximum adoption |
| Apache 2.0 | Larger projects, need patent protection |
| GPL v3 | Never want derivatives closed |
| AGPL | Server-side code you want to stay open |

Default: **Apache 2.0**.

---

## PART 8 — HERO IMAGE (end-to-end visual workflow)

Every publish MUST include a hero image. This section covers: prompt generation, upload, and social preview.

### Brand Color Palette (default)

Use these unless the project has its own palette:

| Role | Hex | Usage |
|------|-----|-------|
| Background | `#1C1C1E` or `#0A0A0F` | Dark graphite base |
| Accent 1 | `#00BFFF` | Cyan electric blue — primary highlights, nodes, lines |
| Accent 2 | `#7B2FBE` | Violet — secondary nodes, depth |
| Warning/Energy | `#FF4444` | Red/orange — accent nodes, urgency |
| Text | `#FFFFFF` | White — titles, headings |
| Subtext | `#8b95a5` or `#CCCCCC` | Gray — subtitles, secondary text |

**Font:** Inter (Bold for titles, Regular for body). Sans-serif, clean.

**Style:** Corporate cyberpunk B2B — dark base, luminous accents, HUD elements, minimal, professional.

### Hero Image Prompt Template

Generate this prompt for the user, adapting `{PROJECT_NAME}`, `{TAGLINE}`, and `{DESCRIPTION}`:

```
Professional GitHub repository hero banner, 1200x630 pixels, horizontal.

Background: deep dark gradient from #0A0A0F to #1C1C1E. Subtle hexagonal
grid pattern at 8% opacity.

Center: abstract knowledge graph — 15-20 glowing nodes in organic clusters.
Colors: cyan (#00BFFF) primary, violet (#7B2FBE) secondary, orange (#FF4444)
accent. Thin luminous connection lines at 40% opacity between nodes.

Typography (left-aligned, upper third):
- "{PROJECT_NAME}" — large white Inter Bold
- "{TAGLINE}" — medium gray (#8b95a5) Inter Regular
- "{DESCRIPTION}" — smaller gray

Bottom-right: 2-3 minimal line-art icons in gray (#4a5568) representing
the tool's core functions.

Style: corporate cyberpunk B2B, dark graphite, cyan accents, professional,
clean minimal design. No people, no 3D renders, no clutter.
```

**Platform suffixes:**
- Midjourney: `--style raw --v 6.1 --ar 2:1 --no people hands screens text watermark`
- DALL-E: size 1792x1024, crop to 1200x630 after
- Nano Banana: add `--quality high`, negative: `no text, no watermark, no blur, no anime`

### Upload Workflow (4 steps)

**Step 1 — Generate**
Copy the prompt above (with project-specific values) into Nano Banana, Midjourney, or DALL-E. If not perfect, iterate: "darker background", "bigger title", "fewer nodes".

**Step 2 — Save and hand off**
Save the image to Desktop. Tell Mersi: "Картинка готова, загрузи" and paste the file path or screenshot. Mersi will:
```bash
mkdir -p <repo>/assets
cp <image_path> <repo>/assets/hero.png
# Insert into README.md at top:
# ![Project Name](assets/hero.png)
git add assets/hero.png README.md
git commit -m "Add hero image banner"
git push origin master
```

**Step 3 — Set Social Preview**
This is the image shown when sharing the repo link in Telegram, Twitter, Slack, LinkedIn.

1. Open `https://github.com/<owner>/<repo>/settings`
2. Scroll to **Social preview**
3. Click **Edit** → **Upload an image**
4. Upload the same `hero.png` file
5. Click **Save**

After this, any shared link to the repo shows the banner instead of GitHub's default gray card.

**Step 4 — Verify**
Paste the repo URL into Telegram (private chat with yourself). It should render the hero image as a rich preview card. If it shows the old default — wait 5-10 minutes for cache to update, or use https://www.opengraph.xyz/ to check.

### Checklist

- [ ] Hero image generated (1200x630, dark theme, brand colors)
- [ ] Image in `assets/hero.png` in repo
- [ ] `![...](assets/hero.png)` at top of README.md
- [ ] Social Preview uploaded in repo Settings
- [ ] Rich preview verified in Telegram/Twitter

## Lessons Learned
### [2026-06-22] Profile README project table becomes stale - new repos are published but not added to the profile page
**Problem:** Profile README project table becomes stale - new repos are published but not added to the profile page
**Solution:** After every successful repo publish, update the Profile README (your-github-username/your-github-username README.md) - add new project to the Projects table. This is the LAST step of every publish workflow, after release creation.

### [2026-06-22] GitHub caches contributors permanently - even after force-push removing Co-Authored-By, the bot account stays in Contributors sidebar forever
**Problem:** GitHub caches contributors permanently - even after force-push removing Co-Authored-By, the bot account stays in Contributors sidebar forever
**Solution:** Never add Co-Authored-By in the FIRST commit. Force-push does not clear GitHub contributor cache. If contaminated, the only fix is delete repo and recreate from scratch with clean history. Prevention is the only cure.

### [2026-06-22] Co-Authored-By line adds Claude as visible co-author on GitHub commits, reducing trust from visitors
**Problem:** Co-Authored-By line adds Claude as visible co-author on GitHub commits, reducing trust from visitors
**Solution:** Never add Co-Authored-By lines when committing for GitHub publication. Commits should show only User as author. This applies to all public repos.

### [2026-06-20] Commit messages exposed internal process — 'Discoverability upgrade', 'Add badges' — looks like self-promotion to visitors
**Problem:** Commit messages exposed internal process — 'Discoverability upgrade', 'Add badges' — looks like self-promotion to visitors
**Solution:** Commit messages must describe value for the user, not author's actions. Bad: 'Discoverability upgrade'. Good: 'Add docs, issue templates, and project banner'. Rule: visitor sees commits on repo front page — every message should read like a changelog entry

### [2026-06-20] Hero image workflow was ad-hoc — prompt generated separately, upload steps explained verbally each time
**Problem:** Hero image workflow was ad-hoc — prompt generated separately, upload steps explained verbally each time
**Solution:** Added PART 8 with: brand color palette, prompt template with variables, 4-step upload workflow (generate → hand off → social preview → verify), platform suffixes, checklist


### [2026-06-20] v1 covered only security and basic workflow — repos didn't gain traction
**Problem:** v1 covered only security and basic workflow — repos didn't gain traction
**Solution:** v2 adds 7 sections: directory structure from top repos, README storytelling formula, discoverability levers, promotion checklist (Reddit/HN/X), maintenance strategy, common mistakes table
