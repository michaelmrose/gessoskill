# Gessoskill

Operational and architectural context for AI-assisted Gesso development.
This public repository is the onboarding corpus, not the Gesso implementation
or a private conversation history store. Modernization is tracked in
[modernization.md](modernization.md).

## Bootstrap from a fresh conversation

> Read michaelmrose/gessoskill main README.md. Acquire and verify the
> current context and all three source archives. Follow SKILL.md and
> gesso-git-workflow.md. Recover the latest relevant original conversation
> and demonstrate the starting position before editing.

Read this README directly through GitHub. For Gesso development use the
lightweight context below, [Gesso application-assurance](gesso-source-retrieval.md)
and [Gessoplan r5.1 and Ygg main including Shard](repository-archives.md).
Report all four full SHAs and verified extraction paths. If a required
artifact fails, report the failure and stop dependent development. Individual
files and older snapshots cannot satisfy an exact-artifact request.

**Before editing**, complete the [startup check](SKILL.md#3-required-reading-and-task-specific-reading).
A list of downloads or hashes alone is insufficient. In active Gesso development
`next` includes testing, one atomic GitHub commit and remote verification
under [gesso-git-workflow.md](gesso-git-workflow.md). The installer guide
applies only when explicitly requested.

### 1. Resolve and locate

Discover the connected GitHub fetch and binary artifact download operations.
Fetch https://api.github.com/repos/michaelmrose/gessoskill/branches/main and
record the full commit.sha as H. Fetch the artifact collection:

```text
https://api.github.com/repos/michaelmrose/gessoskill/actions/artifacts?name=gessoskill-context-<H>
```

Replace <H> with the exact SHA. Choose a non-expired artifact named exactly
gessoskill-context-<H>, with workflow_run.head_sha equal to H and
workflow_run.head_branch equal to main. Check that its producing workflow,
Gessoskill context snapshot (.github/workflows/gessoskill-context.yml),
succeeded. Resolve multiple matches using the successful run; follow
pagination as necessary. Record the artifact ID, run ID and outer SHA-256
digest when available. Never choose a different commit by timestamp.

### 2. Obtain binary bytes

Use the dedicated GitHub artifact download operation (not text fetch).
The previously available connector schema is:

```javascript
const r = await tools.mcp__GitHub__download_workflow_artifact({
  repo_full_name: "michaelmrose/gessoskill",
  artifact_id: 123456789, // substitute the discovered ID
  file_name: "gessoskill-context.zip"
});
text({file_id: r.result.file_uri.file_id, file_name: r.result.file_name});
```

Check the actual tool-provided mount path in the current execution environment.
If not mounted, use supported file materialization if available. Do not claim
to have read the archive without access to its bytes, or disclose a signed
temporary download URL.

### 3. Verify and read

The outer ZIP contains revision.txt, SHA256SUMS, and context/ followed by
the original Markdown paths. It deliberately excludes cljtools, Git history,
and non-context files. The publisher selects regular committed .md files
at the root or under architecture/, dependencies/, docs/, testing/, and
workflow/, rejects empty or non-text content, and requires the established
root corpus. Private exports must never be committed to this public repo. Path and text
validation are not a privacy scanner; any eligible public Markdown can be
published. Review the actual committed content before pushing.

Verify the outer digest from GitHub if available, ZIP integrity, unique safe
member names, exact revision metadata (repository=michaelmrose/gessoskill,
ref=refs/heads/main, commit=H), and every file against SHA256SUMS. Require
the manifest to cover all context files exactly. Allow directory entries
only within context/, reject links and traversal, and extract only validated
regular UTF-8 Markdown into a fresh directory. The following example reads and
verifies the actual bytes before writing anything:

```python
from pathlib import Path, PurePosixPath
import hashlib, re, stat, tempfile, zipfile

archive = Path("/mnt/data/gessoskill-context.zip")  # actual mounted path
head = "<resolved H>"
digest = None  # or the observed "sha256:..." from GitHub
if digest is not None:
    assert "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest() == digest

with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    infos = z.infolist()
    names = [i.filename for i in infos]
    assert len(names) == len(set(names)), "duplicate ZIP member"
    files = {}
    for i in infos:
        p = PurePosixPath(i.filename)
        assert not p.is_absolute() and all(
            re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", part)
            for part in p.parts
        ) and str(p) == i.filename.rstrip("/")
        kind = stat.S_IFMT(i.external_attr >> 16)
        if i.is_dir():
            assert p.parts[0] == "context" and kind in (0, stat.S_IFDIR)
            continue
        assert kind in (0, stat.S_IFREG)
        files[i.filename] = z.read(i)
    meta_lines = files.pop("revision.txt").decode("utf-8").splitlines()
    assert len(meta_lines) == 3
    meta = dict(line.split("=", 1) for line in meta_lines)
    assert meta == {"repository": "michaelmrose/gessoskill",
                    "ref": "refs/heads/main", "commit": head}
    expected = {}
    for line in files.pop("SHA256SUMS").decode("ascii").splitlines():
        sha, name = line.split("  ", 1)
        assert re.fullmatch(r"[0-9a-f]{64}", sha) and name not in expected
        expected[name] = sha
    assert set(files) == set(expected)
    for name, data in files.items():
        p = PurePosixPath(name)
        assert len(p.parts) >= 2 and p.parts[0] == "context" and p.suffix == ".md"
        assert len(p.parts) == 2 or p.parts[1] in {
            "architecture", "dependencies", "docs", "testing", "workflow"}
        assert hashlib.sha256(data).hexdigest() == expected[name]
        decoded = data.decode("utf-8")
        assert decoded.strip() and all(
            ord(c) >= 32 and ord(c) != 127 or c in "\t\r\n" for c in decoded)
    required = {"README.md", "SKILL.md", "modernization.md", "gesso-source-retrieval.md",
                "revision-workflow.md", "workflow.md", "git-commit.md",
                "gesso.md", "live.md", "htmx.md", "biff-context.md", "ansatz-context.md",
                "xtdb-context.md", "choreo-context.md", "application-assurance-context.md",
                "typed-clojure-context.md", "recife-context.md", "testing-context.md", "handover.md",
                "repository-archives.md", "gesso-git-workflow.md"}
    assert {"context/" + n for n in required} <= files.keys()

root = Path(tempfile.mkdtemp(prefix="gessoskill-", dir=archive.parent))
for name, data in files.items():
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
print("Verified context", head, root / "context", len(files), "documents")
```

Run with assertions enabled, or replace them with explicit exceptions.
Report the exact SHA, path and document count. Require the full 21-document
baseline above; future intentional additions must be reconciled with the publisher.
For an independent audit, compare every extracted document's Git blob identity
(SHA-1 of the bytes prefixed by the Git blob header) to the pinned tree. Recheck
HEAD if the task requires the newest revision.

### 4. Expiration and failure

Artifacts are retained for seven days and regenerated on each main push.
If no matching successful artifact is available, report why. The maintainer
can refresh the snapshot using the Actions UI or
`gh workflow run gessoskill-context.yml --repo michaelmrose/gessoskill --ref main`.
Wait for a successful run before retrying retrieval. For a separate text-only review where permitted,
label any direct retrieval as such. It does not satisfy artifact acquisition.
Do not use an older artifact or a mixed set of moving-branch files.

## Complete repository archives

For bulk acquisition of Gessoplan r5.1, Ygg and Shard, or the complete
Gessoskill repository (including tracked cljtools), use [repository-archives.md](repository-archives.md).
Gessoskill now publishes a separate full-source snapshot on every main push.
The small text-context artifact above remains the default for onboarding.

## Reading order and source authority

Read [SKILL.md](SKILL.md) next: it defines the operating contract, task-specific
reading order, branch selection and assurance distinctions. For Gessoskill
modernization, [modernization.md](modernization.md) records the resumable work
ledger. For implementation work, [gesso-source-retrieval.md](gesso-source-retrieval.md)
defines how to acquire the current Gesso application-assurance source. Consult
the relevant accepted design on [Gessoplan r5.1](https://github.com/michaelmrose/gessoplan/tree/r5.1).
The plan is the intended architecture, not a claim of implementation completion.

For continuation from a previous conversation, follow [handover.md](handover.md)
to reconcile the latest relevant Gessohistory exchange, pending deliveries and actual
current repository state. The public context and source artifacts do not
contain the predecessor export.
