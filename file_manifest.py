#!/usr/bin/env python3
"""Deterministic, dependency-free file manifest for delivery evidence.

Emits a JSON document with the relative path, size, mode and SHA-256 of every
regular file under a root. Symlinks and non-regular files are skipped, `.git`
is skipped, and paths are sorted. An optional exclude pattern is matched against
the relative path and the basename.
"""
import argparse
import fnmatch
import hashlib
import json
import os
import stat
import sys
from pathlib import Path


class ManifestError(RuntimeError):
    pass


def _sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _excluded(relative, name, patterns):
    return any(fnmatch.fnmatchcase(relative, pattern)
               or fnmatch.fnmatchcase(name, pattern)
               for pattern in patterns)


def build_manifest(root, excludes=()):
    root = Path(root)
    if root.is_symlink() or not root.exists():
        raise ManifestError(f"ROOT_INVALID={root}")
    if not root.is_dir():
        raise ManifestError(f"ROOT_NOT_DIRECTORY={root}")
    root = root.resolve()
    entries = []
    for directory, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(name for name in dirnames if name != ".git")
        for name in sorted(filenames):
            path = Path(directory) / name
            relative = path.relative_to(root).as_posix()
            if ".git" in Path(relative).parts:
                continue
            if _excluded(relative, name, excludes):
                continue
            info = os.lstat(path)
            if stat.S_ISLNK(info.st_mode) or not stat.S_ISREG(info.st_mode):
                continue
            entries.append({
                "path": relative,
                "size": info.st_size,
                "mode": format(stat.S_IMODE(info.st_mode), "04o"),
                "sha256": _sha256(path),
            })
    entries.sort(key=lambda item: item["path"])
    return {
        "root": str(root),
        "files": entries,
        "count": len(entries),
        "total_bytes": sum(item["size"] for item in entries),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args(argv)
    try:
        manifest = build_manifest(args.root, args.exclude)
    except (ManifestError, OSError) as error:
        print(f"MANIFEST_ERROR={error}", file=sys.stderr)
        return 2
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
