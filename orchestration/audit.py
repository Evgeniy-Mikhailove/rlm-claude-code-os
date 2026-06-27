#!/usr/bin/env python3
"""
Skill Audit — health check for all registered tools.

Usage:
  python audit.py           # Full audit
  python audit.py --quick   # Only check file existence

Checks:
  1. All skills in REGISTRY.json exist on disk
  2. Orphan skills (on disk but not in registry)
  3. Skills without triggers (invisible to router)
  4. Duplicate group assignments
  5. Registry vs INDEX.md consistency
"""

import json, sys, os, io, re
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

SKILLS_DIR = Path.home() / ".claude" / "skills"
REGISTRY_PATH = Path.home() / ".claude" / "orchestration" / "REGISTRY.json"
INDEX_PATH = SKILLS_DIR / "INDEX.md"


def load_registry():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def get_disk_skills():
    skills = set()
    for item in SKILLS_DIR.iterdir():
        if item.is_dir() and (item / "SKILL.md").exists():
            skills.add(item.name)
    return skills


def get_index_skills():
    skills = set()
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\|\s*`([a-z][a-z0-9-]+)`\s*\|", line)
            if m:
                skills.add(m.group(1))
    return skills


def audit(quick=False):
    registry = load_registry()
    reg_skills = {s["id"]: s for s in registry["skills"]}
    disk_skills = get_disk_skills()
    index_skills = get_index_skills()

    issues = []
    warnings = []
    stats = {
        "registered": len(reg_skills),
        "on_disk": len(disk_skills),
        "in_index": len(index_skills),
        "packages": len(registry.get("packages", [])),
        "package_skills": sum(p.get("total_skills", 0) for p in registry.get("packages", [])),
    }

    # 1. Registry skills missing from disk
    missing_on_disk = []
    for sid, skill in reg_skills.items():
        skill_path = skill.get("path", "")
        if skill_path:
            p = Path(skill_path.replace("~", str(Path.home())).replace("/", os.sep))
            if not p.exists():
                p2 = SKILLS_DIR / sid / "SKILL.md"
                if not p2.exists():
                    missing_on_disk.append(sid)

    if missing_on_disk:
        issues.append(f"MISSING ON DISK ({len(missing_on_disk)}): {', '.join(missing_on_disk[:10])}")

    # 2. Orphan skills (on disk, not in registry)
    orphans = disk_skills - set(reg_skills.keys()) - {"cybersecurity-skills"}
    if orphans:
        warnings.append(f"ORPHANS — on disk but not in REGISTRY ({len(orphans)}): {', '.join(sorted(orphans)[:10])}")

    # 3. Skills without triggers
    no_triggers = [s["id"] for s in registry["skills"] if not s.get("triggers") and s.get("priority") != "duplicate"]
    if no_triggers:
        warnings.append(f"NO TRIGGERS ({len(no_triggers)}): {', '.join(no_triggers[:10])}")

    if quick:
        print_report(stats, issues, warnings)
        return

    # 4. Registry vs INDEX consistency
    reg_ids = set(reg_skills.keys())
    in_reg_not_index = reg_ids - index_skills
    in_index_not_reg = index_skills - reg_ids - {"cybersecurity-skills"}

    if in_reg_not_index:
        warnings.append(f"IN REGISTRY NOT INDEX ({len(in_reg_not_index)}): {', '.join(sorted(in_reg_not_index)[:10])}")
    if in_index_not_reg:
        warnings.append(f"IN INDEX NOT REGISTRY ({len(in_index_not_reg)}): {', '.join(sorted(in_index_not_reg)[:10])}")

    # 5. Group distribution
    group_counts = {}
    for s in registry["skills"]:
        g = s.get("group", "unknown")
        group_counts[g] = group_counts.get(g, 0) + 1

    # 6. Duplicates check
    dupes = [s for s in registry["skills"] if s.get("priority") == "duplicate"]

    # 7. Cybersecurity package health
    cyber_pkg = None
    for pkg in registry.get("packages", []):
        if pkg["id"] == "cybersecurity-skills":
            cyber_pkg = pkg
            break

    pkg_health = "N/A"
    if cyber_pkg:
        idx_path = Path(cyber_pkg.get("index_path", "").replace("\\", "/"))
        skills_dir = Path(cyber_pkg.get("skills_dir", "").replace("\\", "/"))
        if idx_path.exists() and skills_dir.exists():
            actual = len(list(skills_dir.iterdir()))
            expected = cyber_pkg.get("total_skills", 0)
            if actual >= expected * 0.95:
                pkg_health = f"OK ({actual}/{expected} skills on disk)"
            else:
                pkg_health = f"PARTIAL ({actual}/{expected} skills on disk)"
                issues.append(f"Cybersecurity package incomplete: {actual}/{expected}")
        else:
            pkg_health = "MISSING"
            issues.append("Cybersecurity package not found on disk")

    print_report(stats, issues, warnings, group_counts, dupes, pkg_health)


def print_report(stats, issues, warnings, group_counts=None, dupes=None, pkg_health=None):
    print("=" * 60)
    print("  SKILL AUDIT REPORT")
    print("=" * 60)
    print()
    print(f"  Registered skills:  {stats['registered']}")
    print(f"  On disk:            {stats['on_disk']}")
    print(f"  In INDEX.md:        {stats['in_index']}")
    print(f"  Packages:           {stats['packages']} ({stats['package_skills']} skills)")
    print(f"  Total ecosystem:    {stats['registered'] + stats['package_skills']}")
    print()

    if issues:
        print("ISSUES (need attention):")
        for i in issues:
            print(f"  [!] {i}")
        print()

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  [~] {w}")
        print()

    if group_counts:
        print("GROUP DISTRIBUTION:")
        for g, c in sorted(group_counts.items(), key=lambda x: -x[1]):
            bar = "#" * min(c, 30)
            print(f"  {g:30s} {c:3d} {bar}")
        print()

    if dupes:
        print(f"DUPLICATES ({len(dupes)}):")
        for d in dupes:
            print(f"  {d['id']} -> {d.get('replaces_by', '?')}")
        print()

    if pkg_health:
        print(f"CYBERSECURITY PACKAGE: {pkg_health}")
        print()

    if not issues:
        print("STATUS: ALL CLEAR")
    else:
        print(f"STATUS: {len(issues)} ISSUE(S) FOUND")


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    audit(quick)
