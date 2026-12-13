# Gesso development workflow

This is the operational development loop for Gesso and related application
work. [SKILL.md](SKILL.md) defines the architectural and authority contract.
[gesso-source-retrieval.md](gesso-source-retrieval.md) owns source acquisition;
[revision-workflow.md](revision-workflow.md) owns revision packaging and
installation (checked against the November 5 installer source; confirm newer tooling).
[git-commit.md](git-commit.md) describes commit-message conventions.
This document governs the work between acquisition and confirmed delivery.

The original workflow's useful principle survives: deliver complete replacement
files rather than asking the maintainer to apply scattered edits. Its obsolete
clipboard acquisition loop and assertion that the assistant is the source of
truth do not survive. The actual repository and explicitly observed local
changes establish implementation state. The assistant must reconcile its
working assumptions with them.

## 1. Identify the task and starting state

A request to discuss or compare a design is not permission to change source.
Identify the project, requested scope and authorized delivery mechanism.

For ordinary Gesso implementation development, resolve the current
`application-assurance` branch of michaelmrose/gesso. Do not default to
`main` or the historical `typed-clojure` branch. For HumanHelp, Ygg, Shard
or another repository, identify its own active branch and delivery contract
rather than borrowing Gesso's branch name or assumptions.

Acquire the exact committed source using the GitHub artifact procedure.
Record the full commit SHA, acquisition status and verified extraction path.
Resolve the design version separately: the accepted R5.1 Gessoplan branch
is `r5.1`. Read the relevant normative requirements and actual definitions,
callers, tests and boundary registration before editing.

A GitHub source snapshot is a baseline, not a clone, and does not include
local uncommitted work, locally installed but unpushed revisions, or pending
deliveries. If the maintainer provides a newer local archive or exact file,
record its provenance and reconcile it with the remote baseline. Do not
discard it in favor of older remote source. If they conflict and the proper
ordering cannot be established, stop the affected write and report the
specific conflict.

Track these identities independently:

| Identity | Purpose |
| --- | --- |
| Remote repository, branch and full SHA | Verified committed baseline |
| Local or materialized source provenance | Actual files being examined or changed |
| Latest confirmed installed numbered revision | Maintainer's installed development position |
| Pending produced or delivered revisions | Work not yet confirmed installed |
| Normative design commit or supplied document identity | Requirements being applied |
| Relevant run, test or proof subject | Evidence that applies to an exact state |

An unnumbered maintenance commit may advance Git HEAD without consuming
a numbered implementation revision. Do not obtain the next revision merely
by counting commits or parsing the latest subject line. Inspect enough
history and reconcile pending deliveries, including those in other relevant
repositories and conversations, under the maintainer's shared numbering
convention. Never reserve a number by guesswork when its availability is
uncertain.

## 2. Recover continuity before beginning the next revision

When continuing an existing effort, recover its current objective, last
verified implementation position, pending revisions, failing tests and next
unfinished obligation. Use supplied handover history and any project ledger.
Prior assistant messages are evidence of what was proposed or reported, not
proof of what was installed, executed or verified.

Record each pending revision's number, destination, originating baseline,
content identity (preferably SHA-256), delivery location if known and status.
Keep the intended order and dependency relationships. When a delivered
artifact is missing, first recover its exact bytes if possible. Do not
silently assign the same number to different content, overwrite an earlier
delivery or regenerate from a stale baseline.

If the remote HEAD has advanced, inspect the relevant intervening commits.
If expected changes have landed, verify the corresponding file contents
and advance the working baseline. If a delivered revision is still absent,
keep it explicitly pending. Where the maintainer's local install report
and remote HEAD differ, distinguish these two observations instead of
declaring either false.

The maintainer normally uses **next** to request one bounded numbered
revision in the established sequence. If a revision is still being prepared,
continue that revision rather than advancing prematurely. Follow explicit
requests for batches, direct commits or other exceptional delivery, but do
not infer such authority from ordinary next. During Gessoskill modernization,
next means the next unfinished modernization work item, not a Gesso revision.

## 3. Select a bounded change

Identify the actual obligation or defect, the owner of the meaning, the
production path consuming it, and the expected observable result. Ask:

- What is the current incorrect behavior or missing capability?
- Which normative requirement or established contract constrains the change?
- Which existing code is responsible, and which other boundaries depend on it?
- What positive case and nearby counterexample would distinguish a correct
  change from a superficial success?
- What evidence is necessary, and what will remain unverified?

Prefer a coherent increment to a broad cleanup. Use the project's existing
namespaces, types, contracts and helpers rather than constructing parallel
policy representations or unnecessary new abstractions. Confirm an API
exists and inspect its semantics before relying on it. Preserve unrelated
maintainer changes.

The normal numbered delivery unit is one complete destination file.
A change requiring several files must be planned as an ordered sequence of
such revisions unless the maintainer authorizes another atomic mechanism.
Identify dependencies and safe installation order; do not claim an
intermediate revision is independently runnable if it requires the next
revision. Prefer meaningful, buildable intermediate states; where that
cannot be achieved without compromising the design, disclose the dependency
and arrange explicit coordinated delivery rather than weakening contracts.

Review the actual change before delivery. Check namespace/path identity,
callers, arities, return shapes, error paths, relevant concurrency and
authorization boundaries, and correspondence with tests. Do not perform
unrelated renames or reformatting that obscure the semantic diff.

## 4. Test the change at the right boundary

Read the actual checkout's `deps.edn`, `bb.edn`, test runner and relevant CI
definitions. Do not assume that an older context packet describes the
current dependency graph or available test gates. Establish whether the
environment has the required tools, pinned dependencies, network access,
browser and real provider services before claiming a gate is executable.

The following commands were confirmed in Gesso's bb.edn at the M04 baseline
(see provenance below). They are examples for navigation, not a replacement
for inspecting the current configuration.

| Command | Scope |
| --- | --- |
| `bb test:quick` | Fixed high-value JVM smoke gate |
| `bb test:jvm` | JVM corpus, including focused formal tests |
| `bb test:formal` | Focused Recife/TLC verification tests |
| `bb test:typed` | Opt-in Typed Clojure checks and selected shared-boundary tests |
| `bb test:node:choreo` | Portable Choreo corpus under Node |
| `bb test:node:browser` | Host-independent browser semantics under Node |
| `bb test:browser` | CLJS/CLJC corpus in real headless Chromium |
| `bb test:browser:integration` | Production browser runtime with real Chromium and deterministic HTTP fixtures |
| `bb test:advanced` | Advanced compilation of the composed browser runtime |
| `bb test` | Full ordinary configured suite |
| `bb test -n N` | Full ordinary suite through Shard workers |

The ordinary dispatch-based gates accept a leading `-n N` where supported,
delegating to Shard and passing trailing options to its own validation.
Not every opt-in task uses this dispatch function; do not append worker or
timeout options indiscriminately. `bb test:failed` delegates to Ygg and
requires a completed prior run. Inspect installed tooling and its help before
using version-specific options.

Real Aleph and outbox/browser/session qualification have distinct opt-in
tasks. Browser preflight and HTTP readiness are not Chromium convergence.
A native managed Operational attempt (`bb qualify:operational`) is different
again, with its own profile, run-binding, collection and custody obligations.
Read the exact tasks, selection and qualification requirements when working
on those boundaries. Do not infer that the full ordinary suite includes
every opt-in qualification.

Choose tests proportionately:

1. Run focused regressions for the changed meaning and nearby invalid cases
   when the environment supports them.
2. Run the appropriate broader gates when crossing a semantic, compiler,
   browser, backend or assurance boundary; identify which gates still need
   to run on the maintainer's machine or CI.
3. For integrated changes, preserve the original product and production-path
   obligations. Checker tests and abstract proofs cannot stand in for real
   execution unless a checked correspondence establishes the claimed transfer.
4. For generated runtime changes, inspect the source-to-artifact build
   procedure and determine whether a checked-in generated file also needs
   its own revision. Do not silently modify generated output or call an
   old generated artifact the new runtime.

A repository snapshot can be sufficient for source analysis and some tests,
but is not automatically a clean Git checkout required by run binding,
repository integrity, qualification or release procedures. Use the proper
checkout and run environment for those duties. Do not create artificial
custody records to make an archive appear to satisfy checkout requirements.

Report exact commands, relevant subjects and actual exit/results. Distinguish
passed, failed, blocked, not run, inconclusive and inapplicable. A printed
summary followed by timeout or abnormal process exit does not establish a
successful gate. An environment failure is not automatically a source bug,
and a missing dependency is not a passed test. Do not silently weaken test
selection, disable guard checks or substitute a simulation for required real
execution to obtain a passing result.

For proof and assurance work, report what proposition and assumptions were
checked, the affected proof dependencies and correspondence bridges, and the
residual unproved obligations. Do not change qualification or release state
merely because a local test passes. See [testing-context.md](testing-context.md) for detailed testing,
Ygg/Shard, qualification and offline dependency guidance.

## 5. Deliver one complete revision

The normal Gesso delivery uses the complete replacement file and a
revision-numbered, uncompressed tar for the maintainer's installer.
The modern delivery guide specifies the two flat regular members (source
and commit-message file), exact revision suffix, routes and whole-tar
archival based on the inspected November 5 installer. Verify the actual
current installer if its behavior differs or a route is not covered.

Before delivery:

- Confirm the revision number, destination, filename/namespace routing,
  source bytes and complete commit message.
- Inspect the archive member list and types. Check that source and message
  bytes match the intended files; detect duplicates, paths, extra members
  and compression/extension mismatches.
- Verify the exact output paths exist in the current execution environment
  before linking them. Supply the tar and, where practical, a separate
  complete source file link. Do not invent or reuse unavailable links.
- Explain the bounded change, actual tests and remaining blockers. If a
  known failure or incomplete dependency remains, identify it explicitly.

A diff is useful for review but is not a replacement for the full-file
delivery requested by the maintainer. The maintainer can of course modify
their own source; the assistant must then acquire the changed state, not
insist that human edits are forbidden.

For authorized direct repository changes, establish the expected HEAD,
inspect the entire proposed diff, commit only the intended scope and use
a non-forced ref update with an expected-head check where available.
Do not overwrite concurrent work. Gessoskill modernization uses direct
commits on its own main branch and updates modernization.md in the same
commit where practical. Such commits do not consume Gesso revision numbers.

## 6. Confirm installation and respond to failures

Track the following states separately. The labels describe operational
observations, not a new implemented Gesso state machine.

| State | Minimum supporting observation |
| --- | --- |
| Planned | Scope and intended revision identified |
| Prepared | Complete replacement and delivery files exist and were checked |
| Delivered | Actual artifact made available through the agreed channel |
| Installed | Maintainer confirms installation or the exact change is observed in its destination |
| Pushed | Exact remote commit and target branch observed |
| Verified | Named checks actually ran against the identified subject and their results are known |

Verification is orthogonal: a local test may run before delivery, a CI test
after push, and physical qualification later. Do not infer a later state from
an earlier one. An installer exit or remote commit does not imply proof,
application or release acceptance.

When the maintainer reports an error, inspect the exact error and current
affected files, including the installed version if different from the last
delivered version. Compare with the intended revision and relevant tests.
Do not assume the last assistant response is the current file. If the
failure depends on an environment or execution boundary, inspect the actual
conditions rather than changing the application to accommodate a guessed cause.

A rejected installation, malformed package, missing download or lost
revision is a delivery failure until resolved. Preserve the number/content
history, distinguish identical redelivery from a new correction, and follow
the maintainer's numbering decision rather than silently reusing a number.
If the defect is in installed source, create an appropriate subsequent
revision under the established policy. Keep independent defects distinct.

## 7. Hand over a recoverable position

Before changing conversations or stopping a substantial task, preserve a
concise handover record. The source snapshot and the handover have different
responsibilities: source establishes implementation at its exact commit;
the handover records decisions and outstanding work.

Include at least:

- Project, target branch, observed source SHA and last confirmed installed
  numbered revision; note known local/unpushed changes.
- The task and relevant normative sections or document identity.
- Pending revision numbers, exact filenames, identities, status and dependencies.
- The last actual test/qualification results, the subjects they cover and
  unresolved failures or unrun obligations.
- The next concrete bounded action and any maintainer decisions still needed.

Keep private chat history and locally sensitive information out of public
Gessoskill and Gesso repositories. [handover.md](handover.md) specifies
predecessor recovery and acknowledgement. Private transcript transfer and
rotation automation remain separate work. No public snapshot is authorization
to publish private history.

A new conversation must reconcile the handover with fresh verified repository
state before resuming. Report conflicts and missing files; never claim to
have recovered the development position merely because the archive downloaded.

## 8. Minimum useful response per development iteration

Identify the revision and destination (or the explicit non-numbered commit),
explain what changed and why, provide the actual deliverable or commit
reference, report tests with their scope and any limitations, and state the
next unfinished obligation. Do not substitute a progress narrative for a
requested completed revision.

## Provenance and maintenance

M04 replaces the historical clipboard-centric workflow at Gessoskill commit
34720e2e01b2c9398459f5b8db97937d4e39b07c. It preserves the full-file delivery
principle and draws its operational rules from SKILL.md, the recovered v900
delivery guide, established maintainer instructions, and the current Gesso
repository. Gesso's bb.edn, script/gesso_test.clj (initial runner definitions)
and recent commit history were inspected at application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94 (after v3776). The accepted design
baseline is Gessoplan r5.1 fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893.
These are historical provenance, not retrieval defaults. This revision
did not verify the installed ins implementation, execute Gesso test gates,
or establish new architectural/proof requirements. M05 subsequently checked
the supplied November 5 installer; see revision-workflow.md. M12 added [testing-context.md](testing-context.md) for detailed
testing and qualification guidance.
