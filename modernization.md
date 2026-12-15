# Gessoskill modernization plan

## Status and purpose

Status: M01–M14 complete. The strengthened context publication and both
fresh retrieval paths have passed end-to-end verification. No unfinished
modernization items remain; further work requires a new scope.
Conversation handover and explicit recovery acknowledgement are documented.
Testing, Ygg/Shard, qualification and offline dependency guidance are documented.
Component, theme, rendering and HTMX context now distinguish generic and managed paths.
Live guidance now distinguishes ordinary delivery, managed acquisition and durable publication.
Application assurance, correspondence and release boundaries are documented.
Choreo architecture and portable implementation navigation are documented.
Ansatz/Lean, Typed Clojure and Recife context now distinguish their subjects.
Biff and XTDB context now describe the current pins and source-pinned adapter.
SKILL.md defines the operating contract; workflow.md defines the development
loop. [gesso-git-workflow.md](gesso-git-workflow.md) now governs atomic
GitHub publication. Historical installer findings below apply to legacy
packages only.
This document is the durable handover for the modernization effort. If a
conversation is interrupted, read this file from the current Gessoskill HEAD,
inspect the intervening commits and resume the first unfinished work item.
Do not restart the project or treat a conversation's recollection as proof that
an item was completed.

Repositories:

- Gessoskill: https://github.com/michaelmrose/gessoskill, branch `main`.
- Gesso: https://github.com/michaelmrose/gesso, active development branch
  `application-assurance`. The former `typed-clojure` branch is historical.
- Gessoplan: https://github.com/michaelmrose/gessoplan, branch `r5.1` (accepted
  design, per its README and independent final editorial acceptance); resolve
  current HEAD and inspect relevant normative sections. R4 on main is historical
  preservation provenance. At the modernization baseline no Gessoplan artifact
  workflow was assumed; the subsequent archive extension is documented in
  [repository-archives.md](repository-archives.md).

Gessoskill is the operational and architectural onboarding context for AI-assisted
Gesso development. It should let a fresh conversation acquire its instructions,
retrieve the exact current implementation and undertake the next bounded revision
without the maintainer manually attaching a collection of context files.

This is a modernization of existing knowledge, not a wholesale rewrite that
discards useful historical lessons. Preserve valid rules and recurring failure
modes while correcting obsolete claims and reorganizing responsibilities.

## Scope and non-goals

Focus on human-readable text: existing Markdown files, text masquerading as
another format, missing context documents, navigation and retrieval instructions.
Add the minimal GitHub Actions infrastructure necessary to publish a readily
retrievable text-context artifact.

Do not spend this effort rebuilding, updating, repackaging or documenting the
binary toolchain in `cljtools/` in depth. Keep those files unchanged and exclude
them from the ordinary context artifact. A short inventory and a pointer for
optional use are sufficient. Toolchain acquisition and offline dependency
completeness are separate projects.

Do not change Gesso implementation, Gesso's revision numbering, or the canonical
Gessoplan merely to make these documents agree. Identify real conflicts and
refer them to their respective projects. Do not implement the ten-conversation
rotation, private transcript storage or a Google Drive integration here.

Gessoskill is public. Do not put private conversation exports, credentials,
machine-local secrets or unpublished work into it or its artifacts.

## Starting inventory and findings

The uploaded Gessoskill archive and GitHub inventory were examined at the start
of this effort. The starting remote main commit was
`d035f5e358770b1813a2f41ec69e2dfe4705590d`. Recheck current HEAD before editing;
the following is a baseline, not a substitute for current inspection.

| Existing file | Required treatment |
| --- | --- |
| gesso-source-retrieval.md | Preserve the tested retrieval procedure; reconcile it with the new Gessoskill bootstrap and avoid duplicated contradictory instructions. |
| revision-workflow.md | It is actually a 20,480-byte uncompressed tar containing a v900 Markdown file and a commit-message file. Recover the text, preserve the original in Git history, and then modernize the contract. |
| workflow.md | Org-mode text with a Markdown extension. Replace manual clipping and the assertion that the LLM is the source of truth with the verified repository-based workflow. |
| git-commit.md | Also Org-mode text with a Markdown extension. Convert to real Markdown; retain useful commit-message conventions. |
| gesso.md | Retain component, Hiccup, theme and application conventions; distinguish framework authoring from downstream app authoring and introduce modern architecture. |
| live.md | Preserve recurring SSE, swap, continuity and optimism failure modes; reconcile with current managed Live/Choreo semantics. |
| htmx.md | Preserve practical HTMX guidance; verify the actual pinned version and supported attributes, events and extensions. |
| biff-context.md | Correct old dependency pins and describe the actual vendored XTDB adapter and relevant boundaries. |
| ansatz-context.md | Retain exact-proposition and proof-dependency discipline; remove the obsolete v2941–2960 roadmap from permanent guidance. |
| cljtools/ | Leave binary contents alone. Exclude from normal context publication. |

Missing or insufficiently covered topics include Choreo, application admission
and assurance, Typed Clojure, proof correspondence, physical execution and
qualification, and Ygg/Shard testing. Verify these against actual source and
applicable canonical design rather than inventing new APIs.

## Authority and writing principles

Distinguish the following sources and what they establish:

1. Explicit current maintainer instructions govern the work and delivery.
2. Canonical design defines intended semantics and requirements.
3. Exact committed source establishes current implementation.
4. Tests, proof checks and qualification records establish only the claims and
   subjects they actually cover.
5. Prior conversation history explains decisions, open work and intent, but does
   not establish that a change was installed or proved.

Do not resolve a design/implementation discrepancy by pretending either is
something it is not. Mark implemented, planned, unverified and obsolete
material explicitly. Prefer enduring principles and source-navigation guidance
over snapshot-specific progress reports. Version-specific observations must
identify their source revision; current versions should be read from the
verified implementation (e.g. deps.edn), not inferred from old context packets.

Keep context compact enough to read in a fresh conversation. Avoid duplicating
the entire canonical design or source. Give exact paths, relevant vocabulary,
invariants, representative examples and warnings. Do not assert that Gesso's
aspirational end-to-end assurance has already been achieved. Never silently
weaken a gate or treat a simulated, abstract or offline observation as native
qualification evidence.

## Retrieval is an early deliverable

Gesso already has a working source publication mechanism:
`.github/workflows/gesso-source.yml` produces
`gesso-source-<full commit SHA>` artifacts on application-assurance pushes.
The archive includes committed source, SHA256SUMS and revision.txt. The
successful full-archive test used commit
`2a24e3a55b72664dc7b6d289edb4f5706bf05b94` and artifact 16690405744
(6.11 MiB). Those identifiers are historical evidence, never retrieval defaults.

Apply the same mechanism to Gessoskill on main, with a small context-only
snapshot, not a copy of the large uploaded tarball:

- Add a dedicated GitHub Actions workflow on every main push and manual
  dispatch where supported. Check out the exact event commit and verify it.
- Package the tracked instructional text, including README, SKILL, this
  modernization charter, and any future text subdirectories. Use an explicit
  inclusion policy; never accidentally include cljtools, Git history, build
  output or private exports. Validate that selected files are regular UTF-8
  text (reject embedded NUL/binary data and the misnamed nested tar).
- Publish `gessoskill-context-<full commit SHA>` with a documented archive
  layout, SHA-256 manifest and revision metadata. Use bounded retention
  (initially seven days, matching Gesso). Account for the possibility of an
  expired current-HEAD artifact: provide a documented refresh procedure or
  a pinned-commit text retrieval fallback. Do not silently fetch an older
  artifact.
- Test actual connector discovery, HEAD resolution, artifact lookup,
  dedicated binary download, local byte access, integrity verification and
  safe extraction. Check that all required documents are present and that
  no cljtools binaries are included. Record the observed artifact ID, commit
  and result, not a claim based only on a green workflow.

The bootstrap must not be circular: a fresh assistant cannot need an artifact
to discover how to retrieve that artifact. Provide a small directly readable
root README.md at a stable GitHub location, containing the minimum instructions
for resolving main, locating the exact artifact, obtaining its ZIP bytes via
the GitHub connector and verifying/extracting it. Include a short invocation
that the maintainer can put into the base conversation.

Discover available tools in the current session rather than assuming their
names will never change. The currently demonstrated operations are GitHub
fetch (branch and artifact-list API URLs), download_workflow_artifact
(repo_full_name and artifact_id), and local archive inspection. The existing
gesso-source-retrieval.md supplies a detailed reference. Prefer a workflow run
and artifact whose recorded head SHA is exactly the resolved SHA; reject
expired, absent or ambiguous results. Report inability to obtain bytes honestly.

## Target information architecture

Begin with a small root README.md (onboarding and retrieval), SKILL.md
(operating contract and reading order), modernization.md (this resumable plan)
and the existing documents. Keep stable filenames where practical; introduce
subdirectories only when useful, updating all references in the same commit.
Avoid gratuitous file moves while conversations still depend on old names.

Separate operational workflow and revision delivery from architecture,
dependency context, testing/qualification and optional tools. Each topic
should have one authoritative home. Other documents should link to it rather
than repeat conflicting copies. Mark historical material as such.

## Ordered work ledger

Each item is a bounded work unit, not a promised number of Gesso revisions.
Use independent Gessoskill commits. The initial modernization charter does not
consume a Gesso implementation revision number. A work item can be split when
needed; related changes (e.g. a file move and reference repair) may be committed
together to keep the repository coherent. Do not modify Gesso as part of these
commits without separate instruction.

- [x] M01 — Recovered revision-workflow.md as genuine Markdown. Inspected
  both regular members of original Git blob
  `678256fe24ca8d8ae9e2e6ee990963dfc79c5fa0` (the v900 guide and its commit
  message, subject `Document standalone revision installation`). Preserved
  the substantive delivery and installer rules; removed the fixed next
  revision assignment and labeled the old installer bootstrap historical.
  The original archive remains in Git history. This ledger update and the
  repaired guide are committed together. Current installer correspondence
  and full workflow modernization remain open in M05.
- [x] M02 — Implemented and verified context-only publication and bootstrap.
  Implementation commit `27226218f81a7b0cd2929522d13a019184666e94`:
  README.md, .github/workflows/gessoskill-context.yml and
  .github/scripts/publish-context.py. GitHub Actions run 49148752534 succeeded;
  artifact 16691081585 was discovered by exact HEAD and downloaded through
  the dedicated connector into the execution environment. Outer SHA-256
  `a75ff43291328c562c8b3846e7d6ab90101d8e3db4563777f04d4d1edc74e424` matched.
  The ZIP was 52,888 bytes and contained 11 validated text documents
  (126,622 bytes), revision.txt and SHA256SUMS, without cljtools. Every
  document checksum, exact metadata, ZIP integrity, UTF-8 and safe member
  validation passed. The README Python example was executed against the
  downloaded artifact and passed. Local tests of the exact publisher blob
  `9d3fad390727d5844283b686e3780d864ffbc545` confirmed committed-byte selection,
  directory exclusion, checksum generation, and rejection of wrong HEAD,
  binary Markdown and symlinks. These IDs are historical evidence, not
  retrieval defaults. Recording completion creates a new HEAD; subsequent
  retrieval must resolve that new HEAD and its own artifact.
- [x] M03 — Added SKILL.md as the operating contract; reconciled README and
  gesso-source-retrieval.md and required SKILL.md in publisher and verifier.
  The contract records its design and implementation basis: attached combined
  Org plan (still labeled r5-draft), accepted Gessoplan r5.1 README and final
  editorial acceptance at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893, and
  Gesso application-assurance at 2a24e3a55b72664dc7b6d289edb4f5706bf05b94.
  Preserved scope distinctions and warned against obsolete workflow claims
  until M04/M05. No full design audit, dependency qualification or Gesso
  implementation changes are claimed. See SKILL.md section 7 for provenance.
- [x] M04 — Replaced the clipboard-centric workflow.md with the verified
  repository-based development loop. Preserved complete-file delivery and
  bounded revision discipline; distinguished remote, local, pending and
  installed state, test subjects and handover obligations. Checked current
  Gesso bb.edn, initial test-runner definitions and recent commits at
  2a24e3a55b72664dc7b6d289edb4f5706bf05b94; documented actual gate distinctions
  without claiming test execution. Updated SKILL.md to remove its obsolete
  workflow warning. M05 installer verification and M12 detailed testing
  guidance remain open. No Gesso source or cljtools modifications.
- [x] M05 — Modernized revision-workflow.md and converted git-commit.md to
  genuine Markdown. Located the maintainer-supplied 2026-11-05 Python ins
  source (SHA-256 5d8c9eb14c583b0b99e5fcc56efaa920a223f418c10d4104e8b00b4bbefb9c1a),
  reviewed it and executed it in disposable Git repositories. Observed
  correct namespace routing, nested non-namespace routing, extensionless
  executable, suffix addition/retention, single-file commit, whole-tar
  archival, invalid-route/suffix/member/identical-byte refusals, cancellation,
  archive collision and commit rollback. Corrected v900 archival claims;
  documented route allowlists, explicit global-numbering responsibility and
  package validation. Reconciled SKILL.md and workflow.md. The live installed
  executable and untested edge cases remain unverified; no Gesso source,
  installer or binary tooling changed.
- [x] M06 — Rewrote biff-context.md and added xtdb-context.md. Inspected
  Gesso dependency declarations, vendor README and adapter transaction,
  authorization, KV and lifecycle implementation, selected model/Live and
  provider-contract/origin source at 2a24e3a55b72664dc7b6d289edb4f5706bf05b94.
  Reviewed Biff 2.0.7 public FX/Graph and FX interpreter/core system source
  at 5a41f2120ca9cb6925165dbe5467e9524756d127 and selected R5.1 normative
  sections at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. Distinguished
  migration/testing adapter from qualified release provider; documented
  explicit value flow, guarded transaction footprints, basis/outcome and
  open provider premises. No XTDB upstream byte/semantic audit, resolved
  JAR verification or tests claimed. Updated SKILL.md reading order.
- [x] M07 — Rewrote ansatz-context.md and added typed-clojure-context.md and
  recife-context.md; reconciled SKILL.md. Inspected current pins, proof kernel,
  central Ansatz pilot, official Lean S0/S1 drivers and formal source, selected
  source-backed typed checkers, four bounded Recife tests and three CI workflows
  at Gesso 2a24e3a55b72664dc7b6d289edb4f5706bf05b94; consulted R5.1 09.05,
  09.07 and 10.10–10.12 at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893.
  Removed stale revision roadmap; distinguished kernel checking, nominal typing,
  exact-subject Lean theorems, finite exploration and physical transfer. Kept
  historical upstream Ansatz navigation with explicit version caveats. No
  fresh proof/test execution or upstream artifact audit claimed.
- [x] M08 — Added choreo-context.md and reconciled SKILL.md reading order.
  Consulted selected normative R5.1 sections in Parts II–VI at
  fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893 and actual Choreo namespace
  descriptions/public function inventory, artifact/registry definitions,
  reference approval example and relevant tree paths at Gesso
  2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Distinguished six global
  operations and seven projected kinds, knowledge/authority, structural
  and witness correspondence, intended operation admission, outcomes,
  provisional state and recovery. Documented scope rather than claiming
  a full source audit, physical correspondence or new test/proof results.
- [x] M09 — Added application-assurance-context.md and updated SKILL.md.
  Consulted selected normative R5.1 sections in Parts VII, IX, X and XI at
  fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893 and actual assurance, preflight,
  proof/certificate, dependency/writer coverage, Operational and release
  namespace descriptions and public inventories at Gesso
  2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Documented source-derived
  obligations, coherent composition and live-handle custody, physical
  correspondence, selected Operational qualification, release decisions and
  fail-closed limits. Distinguished diagnostic reports from issuers and
  declared closure from physical and product completeness. No full issuer
  audit, test run, qualification, new theorem or implementation change claimed.
- [x] M10 — Rewrote live.md against Gesso 2a24e3a55b72664dc7b6d289edb4f5706bf05b94
  and selected R5.1 04.13, 04.15, 05.04, 06.05–06.07 at
  fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. Inspected runtime namespace
  contracts, transaction facade, indexed source/coalescing, outbox lease and
  delivery stages, acquisition restrictions, adapter/shell, HTMX optimism
  bridge, continuity and recovery checkpoint. Preserved historical DOM and
  integration troubleshooting while separating managed vs unmanaged paths,
  authoritative progression, adoption and debt. Multi-node remains design
  history, not an implementation claim. Updated Choreo cross-reference.
  No full body audit, tests or physical qualification claimed.
- [x] M11 — Updated gesso.md and htmx.md against Gesso
  2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Inspected facade, utilities,
  selected component/form, theme, validation, hyperscript and HTTP/OOB
  source, local theme CSS/build and selected HTMX/SSE WebJar locators.
  Corrected with-oob arities, replacement-only merge-script-attr, theme
  mode attribute and current build output; distinguished plain forms and
  managed operation binding, pre-serialization guard and restricted swap
  semantics. Preserved ordinary authoring and debugging guidance with
  scope warnings. No full upstream JS/component audit or browser execution.
- [x] M12 — Added testing-context.md; reconciled SKILL, workflow, Live and
  application-assurance cross-references. Inspected Gesso gate/runner,
  integrity, native launcher, exporter, hosted workflow and historical
  diagnostic source at 2a24e3a55b72664dc7b6d289edb4f5706bf05b94; Ygg/Shard
  CLI, timeout policy and recovery/timing source at
  c23a04aabfc513b746d239b60cd9cce56b09895d; R5.1 11.05–11.06 and
  12.13–12.14 at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. Documented
  actual ordinary/opt-in selection, adaptive timeout policy, native managed
  custody and lane-specific offline dependencies. Local PATH and cljtools
  archive member inventory checked; missing native tools, no test execution
  or installed-tool qualification. No binary or implementation changes.
- [x] M13 — Added handover.md and reconciled README, SKILL, workflow and
  source-retrieval cross-references. Defined independent source/design/history
  identities, exact pending revision custody, predecessor export interpretation,
  fresh HEAD reconciliation, recovery acknowledgement and serial cutover.
  Based on the exact prior Gessoskill revision and established maintainer
  workflow. No private transfer, actual JSON schema audit or automation
  implementation performed; those remain separate work.
- [x] M14 — Cross-document audit and fresh-context onboarding exercise.
  Reacquire the published current Gessoskill artifact, follow the reading
  order, retrieve current Gesso HEAD, and recover a development position.
  Verify links, UTF-8 text, terminology, branch names, version discipline and
  absence of binary/private content. Resolve contradictions and record any
  remaining blockers.

  M14 audit at 4881ca6b46c33f7306b2c20133ffa3cad6246345: successful
  context run 49155901311, artifact 16693408595 (133449 bytes, SHA-256
  c438d9a0be05366028b4a1b6d2821d5b883da30282b8b83380f6455e98790bce).
  Executed the README verifier and checked all 19 extracted Markdown blob
  identities against the exact Git tree; all matched. All relative Markdown
  file links resolved. Gesso HEAD 2a24e3a55b72664dc7b6d289edb4f5706bf05b94,
  successful run 49146921837/artifact 16690405744, verified outer and inner
  SHA-256 and extracted 3465 regular source files. Read accepted R5.1 README
  and independent acceptance at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893.
  Checked literal source path references (excluded illustrative examples and
  paths explicitly belonging to other repositories), selected pins, helper
  definitions, managed swap restrictions, test and exporter entry points.
  Corrected publication/consumer required corpus from 12 to 19, tightened
  manifest/archive validation, clarified privacy limits, scoped fallback and
  post-modernization continuation. No private transcript, installed
  revision or native qualification is inferred from this exercise.

  Audit corrections committed at e83de4936b3c6d324133836b6ed511b1ed4c0a0b.
  Workflow run 49171001890 completed successfully; downloaded artifact
  16700196734 (134733 bytes, SHA-256
  b2c88b8c086d971108732dd1a8644d99ab0809af85cbbbbcaff6041ec4540e4f).
  Executed the strengthened README verifier against the new binary artifact:
  all 19 required files, manifest checks, exact Git blob IDs and relative
  Markdown file links matched. The updated source verifier independently
  re-extracted the same 3465 Gesso files from the freshly downloaded source
  ZIP. An intentionally incomplete ZIP with handover.md and its manifest
  entry removed was rejected even without a supplied outer digest.
  This is an in-conversation fresh acquisition exercise, not a separate
  fresh ChatGPT session or a real private predecessor rotation. No current
  local installed revision, native toolchain qualification or exhaustive
  API/design audit was established. The completion commit changes only this
  ledger; its own publication is a separate exact-HEAD artifact.

## Resumption and verification contract

At the start of each new conversation retrieve current Gessoskill main using
the bootstrap (or use the documented exact-commit text fallback if unavailable).
Read this charter and the commits since the last known checkpoint. Select the
first unfinished work item unless the maintainer explicitly reprioritizes it.

Before a change inspect the relevant existing documents and the exact source
or canonical design needed to support it. Preserve content that remains valid.
Review the resulting diff and validate references and Markdown/text integrity.
When changing a workflow, verify the committed definition and observe an
actual run when possible. Never mark artifact delivery complete on syntax
alone.

After completing a work item, record its status in this ledger with the
relevant commit or observed evidence, and report unresolved questions. Do not
mark a step completed merely because it was proposed or written in a local
working copy. Keep this file current enough that interruption does not lose
the plan.

## Completion criteria

Modernization is complete when the existing instructional text has been
recovered and reconciled, the missing architectural and operational context is
available, and a fresh assistant can use a short stable bootstrap prompt to
retrieve the exact current text corpus and Gesso source without manual file
attachments. Both retrieval paths must have observed end-to-end verification.
No old binary-toolchain work is required for this completion criterion.
Outstanding limitations must be explicit rather than hidden behind a successful
onboarding claim.

## Post-modernization extension — full repository snapshots

The maintainer separately requested full archive workflows for Gessoplan and
Gessoskill. Added Gessoplan r5.1 source publication at
`a75d7ec538bc51af04435267f3818f508d0d3212` and a separate full-source workflow
on Gessoskill main. The existing lightweight context workflow remains the
onboarding default. This is an extension outside the completed M01–M14 ledger;
no canonical design, Gesso implementation or binary tooling changes are made.

The maintainer then requested equivalent Ygg/Shard publication. Ygg main
`c3b6117f8ca48d7d376a21eadc0a148d2404a40f` adds its source workflow and
README instructions. The shared archive guide and testing context now describe
Ygg acquisition; repository-archives.md is required by the context publisher
and README verifier. No tool implementation or installed environment changed.

## Post-modernization extension — recover context before development

The maintainer's Git workflow supersedes the single-file delivery portions
of M04/M05. The startup check now requires a source-grounded explanation of
the next obligation and existing enforcement, with scoped private history
recovery and explicit handling of gaps. The publisher and README verifier
both require the Git guide in the 21-document baseline. These checks establish
document availability. A reviewer must still assess the startup explanation
against the actual sources. No Gesso implementation revision is assigned here.
