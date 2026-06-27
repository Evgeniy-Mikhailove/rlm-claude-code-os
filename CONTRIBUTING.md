# Contributing

## Adding a New Skill

1. Copy `templates/SKILL_TEMPLATE.md` to `skills/your-skill-name/SKILL.md`
2. Fill in the frontmatter (name, description, tags)
3. Write the methodology - be specific about steps, not generic
4. Register it: `python orchestration/skill-register.py skills/your-skill-name/SKILL.md`
5. Submit a PR

### What makes a good skill

- Clear trigger conditions (when should Claude use this?)
- Concrete step-by-step process, not vague advice
- Real examples, not pseudocode
- A "Lessons Learned" section that grows over time

## Improving Existing Skills

If you used a skill and it needed adjustment:

```bash
python orchestration/skill-evolve.py learn <skill-id> "<what didn't work>" "<what you did instead>"
```

Submit the updated `SKILL.md` as a PR.

## Reporting Bugs

Use the Bug Report issue template.

## Code Style

- Python: standard library only (no external dependencies for orchestration scripts)
- Markdown: consistent frontmatter, H2 sections, code blocks with language tags
- No emojis in skill files
- English only in all files
