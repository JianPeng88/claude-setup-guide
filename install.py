#!/usr/bin/env python3
"""Install only this skill. No network calls or account/network changes."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import stat
import sys
import tempfile
import uuid

NAME = "claude-setup-guide"


def absolute(path: Path) -> Path:
    return Path(os.path.abspath(path.expanduser()))


def check_path(path: Path) -> None:
    """Reject symlinks/junctions anywhere in an existing path chain."""
    path = absolute(path)
    for part in [*reversed(path.parents), path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or (
            getattr(info, "st_file_attributes", 0)
            & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
        ):
            raise ValueError(f"Refusing link/reparse-point path: {part}")


def check_tree(root: Path) -> None:
    check_path(root)
    if not root.is_dir():
        raise ValueError("Skill source must be a directory")
    for current, dirs, files in os.walk(root, followlinks=False):
        for name in dirs + files:
            entry = Path(current) / name
            check_path(entry)
            mode = entry.stat().st_mode
            if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
                raise ValueError(f"Refusing special file: {entry}")


def default_root(agent: str, home: Path | None = None) -> Path:
    home = home or Path.home()
    if agent == "claude-code":
        return home / ".claude" / "skills"
    custom = os.environ.get("CODEX_HOME")
    if custom:
        return Path(custom).expanduser() / "skills"
    modern = home / ".agents" / "skills"
    legacy = home / ".codex" / "skills"
    if modern.is_dir():
        return modern
    if legacy.is_dir():
        return legacy
    return modern


def install(source: Path, target_root: Path, update: bool = False) -> dict:
    source, target_root = absolute(source), absolute(target_root)
    destination = target_root / NAME
    check_tree(source)
    if not (source / "SKILL.md").is_file():
        raise ValueError("Source has no SKILL.md")
    check_path(destination)
    if source == destination:
        return {"status": "already-installed", "destination": str(destination)}
    if source in destination.parents or destination in source.parents:
        raise ValueError("Source and destination must not contain each other")
    if destination.exists():
        if not destination.is_dir():
            raise ValueError("Destination exists and is not a directory")
        if not update:
            raise FileExistsError("Skill already exists. Use --update to back it up and replace it.")
        check_tree(destination)

    backup_root = target_root.parent / f"{NAME}-backups"
    check_path(backup_root)
    target_root.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{NAME}-install-", dir=target_root))
    # Every mutable location is derived from these checked absolute roots.
    if staging.parent != target_root or not staging.name.startswith(f".{NAME}-install-"):
        raise ValueError("Invalid staging boundary")
    staged_skill = staging / NAME
    backup = None
    moved_old = False
    try:
        shutil.copytree(source, staged_skill, symlinks=False)
        check_tree(staged_skill)
        if destination.exists():
            backup_root.mkdir(parents=True, exist_ok=True)
            stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            backup = backup_root / f"{stamp}-{uuid.uuid4().hex[:8]}"
            check_path(backup)
            if backup.parent != backup_root or backup.exists():
                raise ValueError("Invalid backup boundary")
            os.replace(destination, backup)
            moved_old = True
        os.replace(staged_skill, destination)
        return {
            "status": "updated" if moved_old else "installed",
            "destination": str(destination),
            "backup": str(backup) if backup else None,
        }
    except Exception:
        if moved_old and backup is not None and backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise
    finally:
        # Delete only the regenerable staging directory created by this call.
        if staging.exists():
            check_tree(staging)
            if staging.parent != target_root or not staging.name.startswith(f".{NAME}-install-"):
                raise ValueError("Refusing cleanup outside staging boundary")
            shutil.rmtree(staging)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("codex", "claude-code"), default="codex")
    parser.add_argument("--target-root", type=Path, help="Override the parent skills directory")
    parser.add_argument("--update", action="store_true", help="Back up existing skill before replacement")
    args = parser.parse_args()
    source = Path(__file__).parent / "skills" / NAME
    try:
        result = install(source, args.target_root or default_root(args.agent), args.update)
    except (OSError, ValueError) as exc:
        print(f"Install stopped: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("Open a new AI session to use the installed skill.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
