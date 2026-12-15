"""Publish only committed instructional Markdown, never cljtools or Git history."""
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

REPO = "michaelmrose/gessoskill"
REF = "refs/heads/main"
CONTEXT_DIRS = {"architecture", "dependencies", "docs", "testing", "workflow"}
REQUIRED = {
    "README.md", "SKILL.md", "modernization.md", "gesso-source-retrieval.md",
    "revision-workflow.md", "workflow.md", "git-commit.md",
    "gesso.md", "live.md", "htmx.md", "biff-context.md", "ansatz-context.md",
    "xtdb-context.md", "choreo-context.md", "application-assurance-context.md",
    "typed-clojure-context.md", "recife-context.md", "testing-context.md", "handover.md",
    "repository-archives.md", "gesso-git-workflow.md",
}
SAFE_COMPONENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")


def git(*args):
    return subprocess.check_output(["git", *args])


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: publish-context.py COMMIT NEW_OUTPUT_DIRECTORY")
    sha, destination = sys.argv[1:]
    if not re.fullmatch(r"[a-f0-9]{40}", sha):
        raise ValueError("expected full commit SHA")
    if git("rev-parse", "HEAD").decode().strip() != sha:
        raise ValueError("checkout does not match requested commit")
    if os.environ.get("GITHUB_REPOSITORY") != REPO or os.environ.get("GITHUB_REF") != REF:
        raise ValueError("unexpected repository or branch")
    output = Path(destination)
    output.mkdir(parents=True, exist_ok=False)
    records = {}
    for entry in git("ls-tree", "-rz", sha).split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        path = PurePosixPath(raw_path.decode("utf-8"))
        if path.suffix != ".md":
            continue
        if len(path.parts) != 1 and path.parts[0] not in CONTEXT_DIRS:
            continue
        if not all(SAFE_COMPONENT.fullmatch(part) for part in path.parts):
            raise ValueError(f"unsafe instructional path: {path}")
        mode, kind, oid = metadata.decode("ascii").split()
        if mode not in {"100644", "100755"} or kind != "blob":
            raise ValueError(f"not a regular tracked file: {path}")
        data = git("cat-file", "blob", oid)
        decoded = data.decode("utf-8", errors="strict")
        if any((ord(c) < 32 and c not in "\t\r\n") or ord(c) == 127 for c in decoded):
            raise ValueError(f"binary/control data in {path}")
        if not decoded.strip():
            raise ValueError(f"empty instructional document: {path}")
        records[path.as_posix()] = data
    missing = REQUIRED - records.keys()
    if missing:
        raise ValueError(f"missing required context: {sorted(missing)}")
    checksums = []
    for name, data in sorted(records.items()):
        relative = "context/" + name
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        checksums.append(f"{hashlib.sha256(data).hexdigest()}  {relative}\n")
    (output / "SHA256SUMS").write_text("".join(checksums), encoding="utf-8")
    (output / "revision.txt").write_text(
        f"repository={REPO}\nref={REF}\ncommit={sha}\n", encoding="utf-8"
    )
    print(f"Packaged {len(records)} text documents ({sum(map(len, records.values()))} bytes) at {sha}")


if __name__ == "__main__":
    main()
