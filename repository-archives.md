# Complete repository source archives

Use the lightweight [README.md](README.md) context bootstrap for ordinary
Gessoskill onboarding. The complete repository archives are separate
acquisition products for bulk plan reading or access to tracked tooling
and source. They contain committed Git tree content, not Git history,
uncommitted files, local ignored build output or private conversations.

## Archive inventory

| Repository | Branch | Workflow | Artifact name prefix | Inner archive / root |
| --- | --- | --- | --- | --- |
| michaelmrose/gesso | application-assurance | Gesso source snapshot | gesso-source- | gesso.tar.gz / gesso/ |
| michaelmrose/gessoplan | r5.1 | Gessoplan source snapshot | gessoplan-source- | gessoplan.tar.gz / gessoplan/ |
| michaelmrose/gessoskill | main | Gessoskill source snapshot | gessoskill-source- | gessoskill.tar.gz / gessoskill/ |
| michaelmrose/ygg | main | Ygg source snapshot | ygg-source- | ygg.tar.gz / ygg/ |

Each full-source artifact is named by its prefix followed by the full
commit SHA. The outer ZIP has exactly the inner tar.gz, SHA256SUMS and
revision.txt. The same retrieval and verification procedure in
[gesso-source-retrieval.md](gesso-source-retrieval.md) applies with
repository, branch, workflow, artifact prefix, tar filename and expected
root substituted together from this table. Never combine an artifact
from one repository or branch with another repository's identity.

Resolve the current branch HEAD from
https://api.github.com/repos/OWNER/REPO/branches/BRANCH, then find the
exact matching artifact at
https://api.github.com/repos/OWNER/REPO/actions/artifacts?name=PREFIX<SHA>.
Replace OWNER, REPO, BRANCH, PREFIX and SHA with the actual values.
Require the matching successful workflow run and nonexpired artifact.
Discover the actual binary download operation and verify the bytes,
revision metadata and inner checksum before safe extraction. Use a fresh
directory for each extraction; recheck HEAD before writes.

## Choose the appropriate archive

- Gessoplan's full archive includes the 192 numbered source units and
  twelve assembled canonical Org publications, reviews, scripts, and
  historical output. Use the r5.1 README and source inventory to identify
  the accepted design. Historical v4 PDF/Org output is not R5.1.
  Publication does not regenerate the plan or prove it correct.
- Gessoskill's full archive deliberately includes the tracked cljtools
  binaries and bundles; it is much larger than the text-only context
  ZIP. Do not download it merely to read the guides. Presence of tools
  does not establish compatibility, dependency completeness or permission
  to execute them. Inspect them only when relevant.
- Ygg's full archive includes both Ygg and Shard executables, supporting
  Clojure/Python source, tests and documentation. It excludes application-local
  .ygg run state, ZFS snapshots and installed dependencies. Use it to inspect
  the current tool implementation, not as evidence of the installed version
  or successful native execution.
- The existing gessoskill-context-<SHA> artifact is unchanged as the
  default onboarding mechanism, omits cljtools, and contains per-document
  checksums rather than an inner tarball.

All four full-source workflows publish on every push to their named branch and
retain artifacts for seven days. Manual dispatch is declared, but GitHub
requires the workflow on the default branch. Gessoplan's historical main
branch was left untouched; do not assume dispatch on r5.1 is available.
If an archive is unavailable or too large for the transfer environment,
use the exact-commit text/tree fallback or a verified manual attachment.
Do not silently use an older snapshot. A publication run is not a test,
proof, or release qualification.
