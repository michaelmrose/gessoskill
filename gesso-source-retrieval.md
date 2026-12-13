# Gesso — retrieving the current source repository in ChatGPT

## Standing instruction for future conversations

This is the Gesso source-acquisition procedure referenced by [SKILL.md](SKILL.md).
Obtain the Gessoskill context itself through [README.md](README.md). The design
source is separate: consult Gessoplan r5.1 as described in SKILL.md and
[repository-archives.md](repository-archives.md). Neither
this archive nor a conversation transcript substitutes for the normative plan.

When asked to examine, continue developing, or recover the current Gesso implementation, obtain the exact current committed source from GitHub Actions before reasoning about the implementation. The user does not need to manually generate or attach a repository tarball.

- Repository: `michaelmrose/gesso` (https://github.com/michaelmrose/gesso)
- Active development branch: `application-assurance`
- Historical development branch: `typed-clojure` — do not use its HEAD as the current development position.
- Workflow: `.github/workflows/gesso-source.yml` (display name: **Gesso source snapshot**)
- Artifact name: `gesso-source-<full commit SHA>`

The source snapshot is an ordinary GitHub Actions ZIP artifact containing a compressed tarball. A dedicated GitHub connector operation can download its binary bytes into the ChatGPT execution environment. This mechanism has been tested successfully with the complete Gesso archive, not merely an individual source file.

## 1. Resolve the exact current HEAD

Use the connected GitHub tools, not ordinary web search, `wget`, or an assumed local Git checkout. Discover the applicable tools in the current conversation; tool availability may vary.

The GitHub `fetch` operation supports the following REST URL:

```text
https://api.github.com/repos/michaelmrose/gesso/branches/application-assurance
```

Read `commit.sha` from the returned JSON. Record the complete SHA as `H`. The remote branch is the source of truth for the current committed revision. Do not use a hard-coded SHA from this document, the default branch, or the newest artifact by timestamp.

An example using the connector tool available when this document was written:

```javascript
const r = await tools.mcp__GitHub__fetch({
  url: "https://api.github.com/repos/michaelmrose/gesso/branches/application-assurance"
});
const H = JSON.parse(r.result.content).commit.sha;
text(H);
```

## 2. Find the artifact for that exact commit

Query the artifacts collection, using the full SHA resolved above:

```text
https://api.github.com/repos/michaelmrose/gesso/actions/artifacts?name=gesso-source-<H>
```

From the returned `artifacts` array, select a record satisfying all of the following:

- `name` equals `gesso-source-<H>` exactly.
- `expired` is false.
- `workflow_run.head_sha` equals `H`.
- `workflow_run.head_branch` equals `application-assurance`.

Record the numerical `id`, the workflow run ID, the artifact size, and its `digest` (SHA-256 of the outer ZIP), when present. If needed, use `fetch_commit_workflow_runs` with the repository, exact commit SHA, and event `push` to inspect the source snapshot workflow's status. An explicitly dispatched run can also produce a snapshot. Prefer a successful run of **Gesso source snapshot** with the matching revision.

Example discovery:

```javascript
const H = "<full SHA obtained in step 1>";
const r = await tools.mcp__GitHub__fetch({
  url: `https://api.github.com/repos/michaelmrose/gesso/actions/artifacts?name=gesso-source-${H}`
});
const result = JSON.parse(r.result.content);
const matches = result.artifacts.filter(a =>
  a.name === `gesso-source-${H}` &&
  a.expired === false &&
  a.workflow_run?.head_sha === H &&
  a.workflow_run?.head_branch === "application-assurance"
);
text(matches.map(a => ({
  id: a.id, name: a.name, digest: a.digest,
  size: a.size_in_bytes, run_id: a.workflow_run.id
})));
```

If several records match, resolve the successful workflow run and select its current, non-expired artifact. Follow pagination if necessary. Never silently substitute an artifact belonging to an older HEAD. If the new workflow is queued, running, failed, or the artifact has expired, report that state explicitly. An older revision may be used only with the user's knowledge and agreement, and must be labelled as such.

## 3. Download the ZIP using the dedicated binary operation

Discover the GitHub operation `download_workflow_artifact`. Do not use the ordinary GitHub `fetch` operation for ZIP bytes: that operation is intended for text and JSON.

The previously verified tool and argument schema were:

```javascript
const r = await tools.mcp__GitHub__download_workflow_artifact({
  repo_full_name: "michaelmrose/gesso",
  artifact_id: 123456789, // Replace with the exact artifact ID from step 2.
  file_name: "gesso-source-snapshot.zip"
});
text({
  artifact_id: r.result.artifact_id,
  file_id: r.result.file_uri.file_id,
  file_name: r.result.file_name
});
```

In the tested ChatGPT environment, the downloaded artifact was automatically mounted at `/mnt/data/gesso-source-snapshot.zip`. A tool-generated attachment notification provided the actual path. Check that the file exists in the active execution environment before using it; do not assume that a connector file reference necessarily establishes a local path. If the file is not auto-mounted, use a supported file-materialization mechanism if available. If the transfer cannot be completed, explain the failure rather than inventing a local path or claiming the source was read.

Do not expose the temporary signed download URL or credentials in the conversation. The artifact ID can be discovered automatically; the user does not need to supply it.

## 4. Verify and extract

The ZIP contains exactly these three files under the current workflow:

```text
SHA256SUMS
gesso.tar.gz
revision.txt
```

`revision.txt` is a simple key/value manifest:

```text
repository=michaelmrose/gesso
ref=refs/heads/application-assurance
commit=<H>
```

`SHA256SUMS` contains the SHA-256 of `gesso.tar.gz`, in standard `sha256sum` format. The tarball has a single top-level `gesso/` directory.

Before using the source:

1. Check the outer ZIP SHA-256 against GitHub's artifact digest, if supplied.
2. Check ZIP integrity and expected members.
3. Verify the manifest repository, branch and exact commit SHA against step 1.
4. Verify the inner tarball SHA-256 against `SHA256SUMS`.
5. Extract into a fresh directory, using safe archive extraction. Do not overwrite a previous working tree or execute anything in the archive just to inspect it.

Example in Python 3.12+ (replace the path, SHA and optional ZIP digest with observed values):

```python
from pathlib import Path, PurePosixPath
import hashlib
import io
import stat
import tarfile
import tempfile
import zipfile

archive = Path('/mnt/data/gesso-source-snapshot.zip')
head = '<full SHA from step 1>'
outer_digest = None  # Or 'sha256:<digest from GitHub artifact metadata>'

assert archive.is_file(), 'Artifact not available locally'
if outer_digest is not None:
    assert 'sha256:' + hashlib.sha256(archive.read_bytes()).hexdigest() == outer_digest

with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None, 'Corrupt ZIP'
    assert sorted(z.namelist()) == ['SHA256SUMS', 'gesso.tar.gz', 'revision.txt']
    for entry in z.infolist():
        assert not entry.is_dir() and stat.S_IFMT(entry.external_attr >> 16) in (0, stat.S_IFREG)
    lines = z.read('revision.txt').decode('utf-8').splitlines()
    assert len(lines) == 3, 'Unexpected revision metadata'
    metadata = dict(line.split('=', 1) for line in lines)
    assert metadata == {
        'repository': 'michaelmrose/gesso',
        'ref': 'refs/heads/application-assurance',
        'commit': head,
    }, 'Revision mismatch'
    checksum, filename = z.read('SHA256SUMS').decode().split()
    assert filename == 'gesso.tar.gz'
    payload = z.read('gesso.tar.gz')
    assert hashlib.sha256(payload).hexdigest() == checksum, 'Tarball checksum mismatch'

root = Path(tempfile.mkdtemp(prefix='gesso-source-', dir='/mnt/data'))
with tarfile.open(fileobj=io.BytesIO(payload), mode='r:gz') as t:
    members = t.getmembers()
    assert len({m.name for m in members}) == len(members), 'Duplicate tar member'
    for m in members:
        p = PurePosixPath(m.name)
        assert p.parts and p.parts[0] == 'gesso' and not p.is_absolute()
        assert '..' not in p.parts and str(p) == m.name
        assert m.isfile() or m.isdir(), 'Unsupported tar member type'
    t.extractall(root, filter='data')

source = root / 'gesso'
assert source.is_dir()
print('Verified commit:', head)
print('Source directory:', source)
print('Files:', sum(m.isfile() for m in members))
```

This conservative verifier supports the current regular-file/directory archive.
If a later Git tree includes legitimate symlinks, inspect them explicitly and
use a separately reviewed extraction contract; do not bypass the refusal.
If Python lacks the `data` extraction filter, use a supported safe extraction approach instead of extracting unvalidated paths. If assertions are disabled in the execution environment, use explicit exceptions for the checks.

## 5. Use the verified source correctly

- Treat the extracted source as the authoritative **committed** implementation at the recorded SHA.
- This is a `git archive`, not a clone. It contains no `.git` directory, history, or local uncommitted files. Files marked `export-ignore` are omitted; submodule and Git LFS content may require separate retrieval if used. Do not assume local build products or ignored files are present.
- Use the GitHub connector for commit history, branch comparisons, and checking or changing remote files. Before making changes, verify the target branch HEAD again; the earlier snapshot may have become stale.
- Preserve the user's existing Gesso revision, testing, packaging, and commit workflows. This retrieval mechanism replaces manual source archive transfer, not those development conventions.
- A successfully generated snapshot establishes source availability, not proof qualification, test success, or release readiness. The qualification workflows run independently.
- Conversation continuity is separate: the source archive does **not** contain the preceding ChatGPT conversation JSON. Obtain that through the user's designated handover mechanism and reconcile it as described in [handover.md](handover.md). Never publish private conversation histories into the public Gesso repository.

Report the verified repository, branch, exact commit and local extraction directory. If any required step fails, identify the specific failure and do not proceed as if verification succeeded.

## 6. Workflow operation and known limits

The source snapshot workflow runs on every push to `application-assurance`, without source-path filtering, and also declares `workflow_dispatch`. It archives the exact checked-out commit with `git archive --format=tar --prefix=gesso/`, compresses it with gzip, and uploads the three files. The artifact is retained for seven days. A rerun can replace the artifact of the same name; always discover the current artifact ID rather than storing one permanently.

If HEAD has changed during retrieval, distinguish a valid snapshot of the earlier observed HEAD from the current HEAD. Resolve the branch again and repeat retrieval if the task requires the newest revision.

GitHub Actions availability, connector access, and artifact retention are external dependencies. If the workflow has not produced a usable artifact for HEAD, the user can inspect https://github.com/michaelmrose/gesso/actions and arrange a successful run. The workflow's manual-dispatch availability may depend on GitHub's default-branch requirements; do not assume dispatch works from every branch. A normal manual attachment remains a fallback if its identity is established.
For scoped work, exact-commit direct GitHub tree/blob retrieval is another
fallback; label it as scoped text retrieval, not a verified full source archive.

## 7. Historical end-to-end verification (not a current HEAD)

The mechanism was established on 2026-12-13 with commit `2a24e3a55b72664dc7b6d289edb4f5706bf05b94`, which also moved the six existing CI push triggers from `typed-clojure` to `application-assurance`.

- Workflow run: `49146921837` (success)
- Artifact ID: `16690405744`
- Artifact name: `gesso-source-2a24e3a55b72664dc7b6d289edb4f5706bf05b94`
- ZIP size reported by GitHub: 6,410,876 bytes (6.11 MiB)
- ZIP digest: `sha256:8ed831018369dc7221fad9cf5273b6254a930fabab33e6e0525eaa2bc434b4cd`
- Inner tarball SHA-256: `8e6cf386fbe22151bdb0e4bdd942c815eafe00c1183d7944d8a7eca692a858a9`

The full binary archive was downloaded through the GitHub connector, its contents and inner checksum were verified, and the tarball was opened in the execution environment. The artifact ID above is evidence of the test only, not an instruction to download that old revision.

## Short invocation for future chats

> Retrieve the exact current HEAD of `michaelmrose/gesso` on `application-assurance` using the GitHub Actions source snapshot workflow, as described in `gesso-source-retrieval.md`. Discover the artifact ID by matching the full commit SHA, download the ZIP using the dedicated GitHub artifact operation, verify its checksums and revision metadata, and extract the repository into the execution environment. Do not silently use an older revision. Report the verified commit and source directory before continuing development.
