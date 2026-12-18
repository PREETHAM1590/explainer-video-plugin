#!/usr/bin/env python3
"""Install the explainer-video skills for AI coding tools other than Claude Code.

The real content stays in skills/ and templates/. This script only makes copies of it in the
folder a tool reads skills from, and --check tells you when those copies are out of date.

  python3 install.py                 # ~/.agents/skills  (Codex, Cursor, Gemini CLI, GitHub Copilot, Devin/Windsurf)
  python3 install.py --cline         # also ~/.cline/skills  (Cline)
  python3 install.py --project DIR   # DIR/.agents/skills instead of your home folder (one project only)
  python3 install.py --check         # exit 1 if an installed copy is missing or differs from this repo
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
TEMPLATES = ROOT / "templates"
ENTRY = "explainer-video"  # the templates ride along inside this skill's folder
SKIP = {"__pycache__", ".DS_Store"}


def front_matter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return out
        key, sep, value = line.partition(":")
        if sep:
            out[key.strip()] = value.strip()
    return None


def validate():
    """Every tool needs a name and a description; several also need the name to match the folder."""
    errors = []
    for folder in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        fm = front_matter(folder / "SKILL.md") if (folder / "SKILL.md").is_file() else None
        if fm is None:
            errors.append(f"{folder.name}: SKILL.md is missing or has no front matter")
        elif fm.get("name") != folder.name:
            errors.append(f"{folder.name}: front matter name is {fm.get('name')!r}, must match the folder")
        elif not fm.get("description"):
            errors.append(f"{folder.name}: front matter has no description")
        elif len(fm["description"]) > 1024:
            errors.append(f"{folder.name}: description is over 1024 characters")
    return errors


def files(folder):
    return {p.relative_to(folder): p for p in folder.rglob("*")
            if p.is_file() and not SKIP.intersection(p.relative_to(folder).parts)}


def wanted():
    """Relative path inside one installed skills folder -> source file in this repo."""
    out = {}
    for folder in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        for rel, src in files(folder).items():
            out[Path(folder.name) / rel] = src
    for rel, src in files(TEMPLATES).items():
        out[Path(ENTRY) / "templates" / rel] = src
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cline", action="store_true", help="also install to .cline/skills")
    ap.add_argument("--project", metavar="DIR", help="install into DIR instead of your home folder")
    ap.add_argument("--check", action="store_true", help="only compare the installed copies with this repo")
    args = ap.parse_args()

    errors = validate()
    if errors:
        print("\n".join(errors))
        return 1

    base = Path(args.project).expanduser().resolve() if args.project else Path.home()
    if args.project and not base.is_dir():
        print(f"{base} is not a folder")
        return 1
    dests = [base / ".agents" / "skills"] + ([base / ".cline" / "skills"] if args.cline else [])
    want = wanted()
    names = sorted({rel.parts[0] for rel in want})

    stale = 0
    for dest in dests:
        if args.check:
            have = {}
            for name in names:
                if (dest / name).is_dir():
                    have.update({Path(name) / rel: p for rel, p in files(dest / name).items()})
            bad = sorted(str(rel) for rel in set(want) | set(have)
                         if rel not in have or rel not in want or have[rel].read_bytes() != want[rel].read_bytes())
            for rel in bad:
                print(f"OUT OF DATE {dest / rel}")
            stale += len(bad)
            if not bad:
                print(f"UP TO DATE  {dest} ({len(names)} skills)")
            continue
        for name in names:  # replace only our own skill folders, never the whole skills folder
            if (dest / name).is_symlink():
                (dest / name).unlink()
            elif (dest / name).exists():
                shutil.rmtree(dest / name)
        for rel, src in want.items():
            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest / rel)
        print(f"INSTALLED   {len(names)} skills in {dest}")

    if stale:
        print("Run install.py again with the same options to update.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
