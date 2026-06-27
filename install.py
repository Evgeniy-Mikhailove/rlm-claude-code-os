#!/usr/bin/env python3
"""
Mersi OS - Installer
Installs the Claude Code Operating System to ~/.claude/
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

CLAUDE_DIR = Path.home() / ".claude"
SKILLS_DIR = CLAUDE_DIR / "skills"
ORCH_DIR = CLAUDE_DIR / "orchestration"

REPO_DIR = Path(__file__).parent
REPO_SKILLS = REPO_DIR / "skills"
REPO_ORCH = REPO_DIR / "orchestration"


def check_python():
    if sys.version_info < (3, 9):
        print("[ERROR] Python 3.9+ required. Current:", sys.version)
        sys.exit(1)
    print(f"[OK] Python {sys.version_info.major}.{sys.version_info.minor}")


def check_claude_code():
    result = subprocess.run(["claude", "--version"], capture_output=True, text=True)
    if result.returncode != 0:
        print("[WARN] Claude Code CLI not found. Install from: https://claude.ai/code")
    else:
        print(f"[OK] Claude Code: {result.stdout.strip()}")


def install_orchestration():
    ORCH_DIR.mkdir(parents=True, exist_ok=True)
    files = list(REPO_ORCH.iterdir())
    for f in files:
        dest = ORCH_DIR / f.name
        if dest.exists():
            print(f"  [SKIP] {f.name} already exists (use --force to overwrite)")
        else:
            shutil.copy2(f, dest)
            print(f"  [+] {f.name}")
    print(f"[OK] Orchestration installed to {ORCH_DIR}")


def install_skills():
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    for skill_dir in REPO_SKILLS.iterdir():
        if not skill_dir.is_dir():
            continue
        dest = SKILLS_DIR / skill_dir.name
        if dest.exists():
            print(f"  [SKIP] skill/{skill_dir.name} already exists")
        else:
            shutil.copytree(skill_dir, dest)
            print(f"  [+] skill/{skill_dir.name}")
    print(f"[OK] Skills installed to {SKILLS_DIR}")


def register_skills():
    router = ORCH_DIR / "skill-register.py"
    if not router.exists():
        print("[WARN] skill-register.py not found, skipping registration")
        return
    for skill_dir in SKILLS_DIR.iterdir():
        skill_md = skill_dir / "SKILL.md"
        if skill_md.exists():
            subprocess.run([sys.executable, str(router), str(skill_md)],
                           capture_output=True)
    print("[OK] Skills registered in REGISTRY.json")


def install_claude_md():
    src = REPO_DIR / "CLAUDE.md"
    dest = CLAUDE_DIR / "CLAUDE.md"
    if dest.exists():
        print(f"[INFO] ~/.claude/CLAUDE.md already exists.")
        print("       Review docs/getting-started.md to merge manually.")
    else:
        shutil.copy2(src, dest)
        print(f"[OK] CLAUDE.md installed to {dest}")


def verify():
    router = ORCH_DIR / "skill-router.py"
    if router.exists():
        result = subprocess.run(
            [sys.executable, str(router), "test routing"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("[OK] skill-router.py works")
        else:
            print("[WARN] skill-router.py returned error:", result.stderr[:100])


def main():
    force = "--force" in sys.argv
    print("\n Mersi OS - Installer\n" + "=" * 40)

    check_python()
    check_claude_code()

    print("\n[1/4] Installing orchestration scripts...")
    install_orchestration()

    print("\n[2/4] Installing skills...")
    install_skills()

    print("\n[3/4] Registering skills...")
    register_skills()

    print("\n[4/4] Installing CLAUDE.md...")
    install_claude_md()

    print("\n[Verify] Testing setup...")
    verify()

    print("\n" + "=" * 40)
    print("Done. Try: python ~/.claude/orchestration/skill-router.py 'your task here'")
    print("Docs: docs/getting-started.md")


if __name__ == "__main__":
    main()
