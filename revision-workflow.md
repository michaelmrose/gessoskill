# Numbered revision delivery and installation

This guide specifies the normal complete-file delivery workflow for Gesso
and participating projects. [SKILL.md](SKILL.md) establishes source and
evidence authority; [workflow.md](workflow.md) governs the development loop;
[git-commit.md](git-commit.md) governs commit messages.

The delivery contract below was checked against the maintainer-supplied
Python installer source dated 2026-11-05 (see provenance). The actual
executable on the maintainer's machine may have changed since that copy.
Confirm the current implementation when a routing or installation behavior
is in doubt. Do not reinstall an historical version to make the documents
true.

## 1. Numbering and responsibility

Use the established shared revision sequence across Gesso and participating
projects and conversations. A normal numbered revision delivers one complete
destination file, including code, test, documentation, generated output or
tooling. Related files ordinarily require consecutive, separately packaged
revisions in dependency order. Do not count a Gessoskill documentation commit
or an explicitly unnumbered maintenance commit as a Gesso delivery.

Determine the next revision using verified commit history, the maintainer's
local installed position and outstanding deliveries. A package may have been
produced but not installed, installed but not pushed, or lost in transfer.
Never assign a revision merely from the remote HEAD subject or assume that
the last assistant response landed.

Maintain number, project, destination, exact source/package identity and
status. Do not silently reuse a number for different bytes. Redelivery of an
identical package is distinct from a corrected revision; resolve collisions,
rejected packages and missing historical revisions under the maintainer's
explicit numbering decisions. The inspected installer checks a package's
number and commit suffix, but does **not** enforce global number uniqueness
across repositories or conversations. That remains an operational obligation.

Ordinary **next** requests one bounded revision, or continuation of a pending
one. Batch delivery, direct GitHub writes, file removals and unusual atomic
changes require the applicable explicit instructions. Gessoskill modernization
uses direct commits on main and its own work ledger.

## 2. Exact package contract

Each normal revision consists of one uncompressed tar file, named after its
complete source member with `.tar` appended, containing exactly two flat,
regular members.

Illustrative number 9001 (not an allocation):

```text
gesso-v9001-src-gesso-live-browser-adapter.cljc.tar
├── gesso-v9001-src-gesso-live-browser-adapter.cljc
└── gesso-v9001-src-gesso-live-browser-adapter-commit.txt
```

The source is the entire destination file, not a diff or a fragment. The
commit member is the source basename with its final extension removed
and `-commit.txt` appended. An extensionless allowed executable simply
appends `-commit.txt` to the entire basename.

Use tar mode `w`, not `w:gz`, and do not include enclosing directories,
duplicate entries, links, manifests, unrelated files or an archive of
archives. The inspected reader accepts logical tar members as reported by
Python tarfile; standard long-name metadata may be necessary for long
revision names. Keep the archive filename and actual member basenames
identical to the agreed naming scheme.

The observed limits are 64 MiB for the source and 256 KiB for the commit
message. Clojure source and the message must be valid UTF-8. All ordinary
text payloads should be valid, complete source in the intended encoding.
The message needs a nonempty first line and no NUL bytes. Include an
imperative subject ending in the exact revision suffix `(v9001)`, followed
by a blank line and a useful body. The installer can add a missing suffix;
a conflicting recognized final suffix is rejected.

For executable payloads preserve executable permission in the tar member.
Do not assume writing a standalone source file automatically marks it
executable.

A Gesso source snapshot or Gessoskill context ZIP is an acquisition artifact,
not an installable revision tar. Never feed either to ins.

## 3. Route and namespace agreement

Use `<project>-v<N>-<route>.<ext>` for ordinary files. The project label is
lowercase and the number is a positive integer without a leading zero.
The supplied Git root determines where installation occurs; the project
label does not select or authenticate a repository.

The following examples use fictitious revision numbers:

| Source member | Destination |
| --- | --- |
| gesso-v9001-src-gesso-live-browser-adapter.cljc | src/gesso/live/browser/adapter.cljc |
| gesso-v9002-test-gesso-live-browser-adapter_test.cljc | test/gesso/live/browser/adapter_test.cljc |
| gesso-v9003-test-gesso-live-application_preflight-relational_definition_test.clj | test/gesso/live/application_preflight/relational_definition_test.clj |
| gesso-v9004-script-gesso_claim_recife.clj | script/gesso_claim_recife.clj |
| gesso-v9005-doc-release-guide.md | doc/release-guide.md |
| gesso-v9006-script-subdir--helper.py | script/subdir/helper.py |
| gesso-v9007-resources-public--js--gesso-live.js | resources/public/js/gesso-live.js |
| gesso-v9008-deps.edn | deps.edn |
| gesso-v9009-bb.edn | bb.edn |
| ygg-v9010-root-ygg | ygg |
| shard-v9011-root-shard | shard |

### Clojure namespace routes

For src and test, use the actual ordinary line-starting (ns ...) declaration.
Split its namespace at dots, convert namespace hyphens to literal filename
underscores, and join those resulting components with single hyphens for
the package route. The installer derives the canonical path independently
and rejects disagreement. Preserve .clj, .cljc or .cljs as appropriate.

A source namespace identified as a test by the inspected installer (a
namespace component named test or a final component ending in -test)
must not be installed in src. Explicit test routes may contain helpers.
The installer checks for duplicate namespaces elsewhere in src and test.
Its lightweight namespace recognition is not a complete Clojure parser
or compiler check.

### Other routes

For script, doc and resources, use double hyphens between nested directory
components; single hyphens and underscores are literal within each component.
Do not apply the Clojure namespace flattening convention to these paths.

The inspected installer has explicit root-file allowances: deps.edn,
bb.edn, build.clj, README.org, CHANGELOG.md and .gitignore (the latter has
a filename-validation edge case for its hidden basename; check the exact
route rather than assuming every allowlisted name is accepted).
The optional root- prefix disambiguates these routes. Extensionless root
executables are restricted to root-ygg and root-shard. Ordinary extension
support is .clj, .cljc, .cljs, .bb, .css, .edn, .fish, .html, .js, .json,
.md, .org, .py, .txt and .gitignore, subject to the route-specific checks.

Do not guess routes for formal/, integration/, vendor/, .github/ or other
unlisted trees, arbitrary root files or extensions. A file existing in
Gesso is not proof that the inspected installer admits its route. Inspect
the current installer and use an explicitly agreed alternative delivery or
direct commit for unsupported destinations. Do not disguise the target as
an allowed path. File deletion and relocation require a separately
authorized operation with exact paths and reasons; a normal package
replaces or creates one file.

## 4. Produce and independently validate each archive

Create the complete revision-named source and message with the correct
bytes in a fresh output directory. Use unique filenames; do not silently
overwrite a previous delivery. The following Python example creates and
checks the two-member archive from existing standalone files. Set the
source path, exact intended destination and revision from verified context,
not the illustrative names in this guide.

```python
from pathlib import Path
import hashlib
import io
import tarfile

source = Path("/mnt/data/<actual revision-named source>")
message = source.with_name(source.stem + "-commit.txt")
archive = source.with_name(source.name + ".tar")
assert source.is_file() and message.is_file() and not archive.exists()

source_bytes = source.read_bytes()
message_bytes = message.read_bytes()
assert len(source_bytes) <= 64 * 1024 * 1024
assert len(message_bytes) <= 256 * 1024
commit_text = message_bytes.decode("utf-8")
assert commit_text.splitlines() and commit_text.splitlines()[0].strip()
assert "\x00" not in commit_text

expected = {source.name: source_bytes, message.name: message_bytes}
with tarfile.open(archive, "x", format=tarfile.PAX_FORMAT) as tar:
    for name, data in expected.items():
        member = tarfile.TarInfo(name)
        member.size = len(data)
        member.mode = (0o755 if name == source.name
                       and source.stat().st_mode & 0o111 else 0o644)
        tar.addfile(member, io.BytesIO(data))

with tarfile.open(archive, "r:") as tar:
    members = tar.getmembers()
    assert len(members) == 2
    assert {m.name for m in members} == set(expected)
    for member in members:
        assert member.isfile() and member.name == Path(member.name).name
        assert tar.extractfile(member).read() == expected[member.name]

print("Package:", archive)
print("SHA256:", hashlib.sha256(archive.read_bytes()).hexdigest())
```

Run with assertions enabled. This verifies structure and bytes, not the
namespace route, exact revision suffix, compilation or test outcomes.
Check those separately, preferably using the actual current installer
validation in a disposable repository. Never run the real installer against
a maintainer repository simply to test a generated artifact.

Before delivery inspect the actual file and message; confirm the intended
path, revision, exact suffix, archive contents and available test evidence.
Verify that the exact downloadable paths exist in the current environment.
Supply the archive link and preferably a separate complete source link.
The standalone source is a convenience for inspection/recovery, not a
third member of the package. If batching, preserve one independently
valid tar per numbered revision and communicate installation order.

## 5. Installation and archival

The maintainer normally invokes the installed Python command with both
the archive and the exact Git root:

```fish
ins /path/to/revision.tar /absolute/path/to/repository
```

Verify the target repository and active branch yourself; the inspected
installer validates the Git root, not the intended branch or project
identity. It checks destination cleanliness, namespace uniqueness,
symlinked destination components, existing identical bytes, archive
structure, and the absence of a collision at old/<archive-name>.

The inspected implementation prints the inferred destination, revision,
effective commit message and archival destination, then asks for creation
approval if necessary and installation approval. Default is No; EOF
cancels. It rechecks relevant target state and package digest after
confirmation, stages files on the repository filesystem, and commits only
the target file using the effective message. Other staged changes are not
included. Existing file mode is retained with executable bits added when
the payload requires them.

**The later installer archives the whole original tar after the commit.**
The historical v900 statement that it copies only the incoming source and
leaves the tar in place is obsolete for the inspected November 5 version.
The archival directory is old/ beside the input tar, not the repository
root. It uses a no-clobber hard link followed by unlinking the original.
It does not separately move a standalone source file; any external
delivery-loop handling of that file is separate.

The original tar contains the supplied message bytes, which can differ
from the installed Git message if ins adds the revision suffix. Include the
correct suffix in the supplied message to avoid that discrepancy.

The code checks the package digest again before archival. A commit failure
with unchanged HEAD triggers attempted restoration of the previous target
and index entry; the original tar remains. If HEAD advanced unexpectedly
or rollback failed, inspect manually. A post-commit archival failure
returns status 3 and explicitly says installation committed: do not
reinstall. Confirm HEAD and inspect the old and original archive locations.
Other validation/installation failures normally return 1, bad usage or
missing archive 2, success 0.

The installer is not a transactional multi-file engine, a global revision
allocator, a full syntax checker or a sandbox. Git hooks and concurrent
mutations may require operator intervention. Do not bypass a refusal to
force an unverified installation.

## 6. Reconcile delivery with actual installed state

Read the effective commit, confirm the expected destination bytes and record
the revision number. Separate prepared, delivered, installed, pushed and
verified states as defined in workflow.md. When remote state is the only
source available, distinguish local installation reports from remote
observations.

Do not treat successful installation as tests, proof qualification,
application acceptance or release admission. Report actual checks and
their subject, failures and unrun obligations.

If the package cannot be downloaded, verify the current path or recover
exact original bytes; do not create a false link or silently assign new
content to the old number. If the installer reports a package structure or
route error, inspect that exact archive and the current installer. If
archival fails after a commit, recover archival custody rather than
installing again. If a genuine source correction is needed, follow the
maintainer's revision allocation and deliver the complete corrected file.

## 7. Provenance and limitations

The original v900 delivery guide and its misplaced tar remain in Gessoskill
history (original blob 678256fe24ca8d8ae9e2e6ee990963dfc79c5fa0; M01
recovery commit 8ce75c512d26e6c23f07c38e2b7b30cef342e0bd). The historical
v899 bootstrap and Fish migration are not current installation tasks.

M05 inspected the maintainer-supplied November 5, 2026 Python ins source
from the prior conversation, excluding its leading File: label. Source
SHA-256: 5d8c9eb14c583b0b99e5fcc56efaa920a223f418c10d4104e8b00b4bbefb9c1a.
No ins implementation was present in the verified Gesso application-assurance
tree at 2a24e3a55b72664dc7b6d289edb4f5706bf05b94. The later supplied copy
was executed against disposable Git repositories: namespace creation and
replacement, revision suffix normalization and retention, single-file
commit with an unrelated staged file, whole-tar archival, mismatched route
and revision rejection, extra-member and identical-source rejection,
cancellation, nested non-namespace routing, extensionless executable,
archive collision and commit-failure rollback all passed.

These observations are scoped to that source, not a claim that the
maintainer's currently installed executable is byte-identical. No
production repository, real installer or Gesso implementation was modified.
Post-commit archival failure, concurrent mutations, every route edge case
and the full installer state space were not exercised. Verify a newer
installer if supplied and amend this guide rather than treating this
historical source identity as current forever.
