#!/usr/bin/env python3
"""Install the explainer-video skills for AI coding tools other than Claude Code.

The real content stays in skills/ and templates/. This script only makes copies of it in the
folder a tool reads skills from, and --check tells you when those copies are out of date.

  python3 install.py                 # ~/.agents/skills  (Codex, Cursor, Gemini CLI, GitHub Copilot, Devin/Windsurf)
  python3 install.py --cline         # also ~/.cline/skills  (Cline); later runs remember this
  python3 install.py --project DIR   # DIR/.agents/skills instead of your home folder (one project only)
  python3 install.py --check         # exit 1 if an installed copy is missing or differs from this repo

On Windows type python (or py) instead of python3; the home folder is C:\\Users\\<you>.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
TEMPLATES = ROOT / "templates"
SKIP = {"__pycache__", ".DS_Store"}
# Written into each skills folder we install to: the skill folders that are ours to replace or remove.
MANIFEST = ".explainer-video-plugin.json"


def is_link(p):
    """A symlink, or on Windows a directory junction (which is_symlink() does not report)."""
    return p.is_symlink() or (hasattr(p, "is_junction") and p.is_junction())


def remove_link(p):
    """Remove the link itself, never what it points to (a junction is removed with rmdir)."""
    if hasattr(p, "is_junction") and p.is_junction():
        os.rmdir(p)
    else:
        p.unlink()


def rename(src, dst):
    """Path.rename with a few retries: on Windows a virus scanner or the search indexer can hold a
    freshly written folder for a moment, and the rename then fails with an access error."""
    for wait in (0.1, 0.3, 1.0, 2.0, None):
        try:
            return src.rename(dst)
        except PermissionError:
            if wait is None or os.name != "nt":
                raise
            time.sleep(wait)


def skill_folders():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir() and not is_link(p))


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
    for folder in skill_folders():
        skill = folder / "SKILL.md"
        fm = front_matter(skill) if skill.is_file() and not is_link(skill) else None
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
    """Regular files under folder. Links are never followed, so a copy cannot pull in a file from elsewhere."""
    out = {}
    for top, dirs, names in os.walk(folder, followlinks=False):
        dirs[:] = [d for d in dirs if d not in SKIP and not is_link(Path(top) / d)]
        for name in names:
            p = Path(top) / name
            if name not in SKIP and not is_link(p) and p.is_file():
                out[p.relative_to(folder)] = p
    return out


def wanted():
    """Relative path inside one installed skills folder -> source file in this repo."""
    out = {}
    templates = files(TEMPLATES)
    for folder in skill_folders():
        for rel, src in files(folder).items():
            out[Path(folder.name) / rel] = src
        # A skill is read on its own, so each one that points at templates/ gets them next to it.
        if "templates/" in (folder / "SKILL.md").read_text(encoding="utf-8"):
            for rel, src in templates.items():
                out[Path(folder.name) / "templates" / rel] = src
    return out


def owned(dest):
    try:
        names = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))["skills"]
        return [n for n in names if isinstance(n, str) and n and Path(n).name == n and n not in (".", "..")]
    except (OSError, ValueError, KeyError, TypeError):
        return []


def check(dest, want, names):
    have = {}
    for name in sorted(set(names) | set(owned(dest))):
        if (dest / name).is_dir() and not is_link(dest / name):
            have.update({Path(name) / rel: p for rel, p in files(dest / name).items()})
    bad = sorted(str(rel) for rel in set(want) | set(have)
                 if rel not in have or rel not in want or have[rel].read_bytes() != want[rel].read_bytes())
    for rel in bad:
        print(f"OUT OF DATE {dest / rel}")
    if not bad:
        print(f"UP TO DATE  {dest} ({len(names)} skills)")
    return len(bad)


def install(dest, want, names):
    """Build the new copies beside the old ones, then swap, so a failed copy leaves the old skills in place."""
    before = owned(dest)
    dest.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".explainer-video-", dir=dest))
    try:
        for rel, src in want.items():
            (stage / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, stage / rel)
        (stage / MANIFEST).write_text(json.dumps({"skills": names}, indent=2) + "\n", encoding="utf-8")
        for name in names:
            old = dest / name
            if is_link(old):
                remove_link(old)
            elif old.exists():
                rename(old, stage / f".old-{name}")
            rename(stage / name, old)
        for name in set(before) - set(names):  # skills this repo no longer has
            gone = dest / name
            if is_link(gone):
                remove_link(gone)
            elif gone.is_dir():
                shutil.rmtree(gone)
        os.replace(stage / MANIFEST, dest / MANIFEST)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    print(f"INSTALLED   {len(names)} skills in {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cline", action="store_true", help="also install to .cline/skills")
    ap.add_argument("--project", metavar="DIR", help="install into DIR instead of your home folder")
    ap.add_argument("--check", action="store_true", help="only compare the installed copies with this repo")
    ap.add_argument("--force", action="store_true",
                    help="replace a skill folder with one of our names that this script did not install")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):  # a folder name the console code page cannot show must not stop the install
        sys.stdout.reconfigure(errors="replace")

    errors = validate()
    if errors:
        print("\n".join(errors))
        return 1

    base = Path(args.project).expanduser().resolve() if args.project else Path.home()
    if args.project and not base.is_dir():
        print(f"{base} is not a folder")
        return 1
    dests = [base / ".agents" / "skills"]
    cline = base / ".cline" / "skills"
    if args.cline or (cline / MANIFEST).is_file():  # an earlier --cline install is kept up to date too
        dests.append(cline)
    if args.project:
        for dest in dests:  # a link inside the project must not send the copies somewhere else
            if not dest.resolve().is_relative_to(base):
                print(f"{dest} is a link to a folder outside {base}; not touching it")
                return 1

    want = wanted()
    names = sorted({rel.parts[0] for rel in want})

    if args.check:
        stale = sum(check(dest, want, names) for dest in dests)
        if stale:
            print("Run install.py again with the same options to update.")
        return 1 if stale else 0

    if not args.force:
        blocked = [dest / name for dest in dests for name in names
                   if name not in owned(dest) and ((dest / name).exists() or is_link(dest / name))]
        if blocked:
            for path in blocked:
                print(f"EXISTS      {path} was not installed by this script")
            print("Nothing was changed. Move those folders away, or run again with --force to replace them.")
            return 1
    for dest in dests:
        install(dest, want, names)
    return 0


if __name__ == "__main__":
    sys.exit(main())
