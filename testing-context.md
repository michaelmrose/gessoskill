# Gesso testing, Ygg/Shard and qualification

Read [SKILL.md](SKILL.md) and [workflow.md](workflow.md) first. This guide
describes the actual test entry points and their evidence boundaries. It
does not certify the current implementation or establish that a particular
environment has the required tools. For the semantics of the proof and
physical obligations, see [application-assurance-context.md](application-assurance-context.md),
[ansatz-context.md](ansatz-context.md), [typed-clojure-context.md](typed-clojure-context.md)
and [recife-context.md](recife-context.md).

## 1. Establish an executable subject

Resolve the actual Gesso source, branch and commit. A GitHub source artifact
is excellent for reading code and some isolated diagnostics, but it is not a
Git checkout. Native qualification and ordinary repository integrity require
their real checkout and environment; do not initialize a fabricated Git
history or synthesize a preflight credential to make an export pass.

Inspect deps.edn, bb.edn, script/gesso_test.clj, script/repo_integrity.fish
and relevant workflows. Record the installed Clojure CLI, Babashka, Java,
Node, browser and exact dependency lane before invoking the test. Record
the intended repository, revision, local differences, generated asset
identity, timezone and external service assumptions when relevant.

The ordinary integrity entry requires a Git root, Fish and the actual
nsof Fish function or command. It checks src/test namespace/path agreement
and duplicate declarations, with a reader fallback for metadata-bearing
namespace symbols. A missing nsof inside a worker is an environment
failure, not a reason to skip or fake the integrity result. Inspect the
actual worker environment and source configuration.

Use a disposable workspace for build and diagnostic work. Do not change
the maintainer's installed tooling, dependency cache, ZFS datasets or
unrelated files just to make a selected run succeed. A clean committed
checkout is necessary but not sufficient for native run custody.

## 2. Ordinary Gesso gates

Run from the actual Gesso root. At the review baseline the public
dispatch-based tasks accept no arguments for direct execution, or a leading
-n N (1–256) followed by Shard options. Scope selection and execution
strategy are independent.

| Command | Selected observation |
| --- | --- |
| bb test | Integrity, advanced build, all JVM tests, Node Choreo, Node browser, real Chromium, browser integration, theme build |
| bb test:quick | Fixed high-value JVM regression subset |
| bb test:jvm | Entire discovered JVM corpus, including focused formal tests |
| bb test:formal | Named Recife/formal tests and explicitly required mixed namespaces |
| bb test:cljs | Advanced build, both Node groups, Chromium corpus and browser integration |
| bb test:node | Node Choreo and Node browser semantics |
| bb test:node:choreo | Portable Choreo corpus and selected correspondence |
| bb test:node:browser | Host-independent browser semantics and selected refinement/exploration |
| bb test:browser | CLJS/CLJC test corpus in real headless Chromium |
| bb test:browser:integration | Advanced build and production runtime against actual Chromium, HTMX/SSE and deterministic HTTP fixtures |
| bb test:advanced | Advanced compilation of composed runtime |
| bb test:themes | Theme build check without overwriting checked-in CSS |
| bb test:failed | Ygg failed selection from completed prior run |

Ordinary direct gates include repository integrity. The full direct JVM
gate executes its corpus in a single child JVM. Shard's prepared inventory
uses a single invocation-level integrity preflight, per-namespace persistent
JVM jobs and six independent subprocess gates. Each job runs with the
appropriate clone-local build inputs; a generated file in one worker's
workspace is not automatically available to another worker.

The runner discovers JVM *_test.clj and *_test.cljc files, demands exact
path/declaration agreement and nonempty unique inventory. Formal selection
combines named tests with required mixed namespaces. CLJS discovery and
portable corpus checks are distinct. A new or renamed test may require
updating the explicit inventory or correspondence controls; do not shrink
a gate just because a namespace is failing.

The quick gate is deliberately fixed, not adaptive or based on duration.
At the inspected source it contains exactly eleven namespaces:

```text
gesso.choreo.semantics-test
gesso.choreo.type-test
gesso.model.command-test
gesso.model.invariant-check-test
gesso.model.resolved-operation-test
gesso.model.tx-refinement-test
gesso.live.application-preflight.semantic-audit-test
gesso.live.browser.adapter-proof-test
gesso.live.optimistic.resolved-operation-test
gesso.assurance.wire-edn-test
gesso.assurance.proof.operation-interface-ordering-test
```

Check quick-test-namespace-names in the actual runner before relying on
this list. Passing quick is not passing the JVM or complete gate. The
historically useful quick gate of about 30 seconds on the maintainer's
machine is not a guaranteed duration or today's measurement.

For a focused direct JVM namespace the actual runner supports:

```sh
bb script/gesso_test.clj jvm:namespace gesso.model.command-test
```

The inventory commands inventory SCOPE, jvm:inventory and
inventory:prepared SCOPE are for selection/diagnosis and supervisor
integration. Do not manually invoke gate:prepared or set
GESSO_SHARD_PREFLIGHT_COMMIT to bypass the real supervisor preflight.
The environment binding is a coordinator contract, not proof of identity
or integrity on its own.

## 3. Ygg and Shard: one repository, separate responsibilities

The tool source is https://github.com/michaelmrose/ygg on main. Both
extensionless executables ygg and shard, their Clojure source under
src/shard/, tests and reset-processes.py live there. Shard is not a
separate verified GitHub repository. Retrieve the exact current main archive
using [repository-archives.md](repository-archives.md) (Ygg source snapshot,
ygg-source-<SHA>). The archive includes both tools but is not an installation.
Resolve its exact HEAD and install
a mutually compatible set under the maintainer's established workflow.
The historical M12 reviewed source is
c23a04aabfc513b746d239b60cd9cce56b09895d. Do not confuse it with whatever
executables happen to be on PATH.

Ygg owns the native ZFS workspace management and operator-facing inspection
and selection commands. Shard owns inventory enumeration, scheduling,
claiming, supervision and execution receipts. Its persistent JVM session
implementation lives in src/shard/runtime/jvm_session.clj and
src/shard/worker/jvm.clj; native admission, namespace custody, PID
namespace and worker observation have separate modules. Shard resolves
its own source from its executable location, not the application bb.edn.

Run application testing commands from the application repository root,
not from .ygg or the Ygg source repository. .ygg is local run/workspace
state, not a location for implementation edits. Worker mountpoints are
.ygg/workers/N and retained run records are .ygg/runs/RUN.

The native scheduler prepares an exact source snapshot and worker clones,
binds the selected inventory, executes repository preflight once, then
dispatches the admitted job kinds. Persistent namespace sessions avoid
repeated JVM startup; they still need isolation, correct classpath and
per-job results. Native worker admission includes bubblewrap/private
loopback checks. A failed confinement or loopback prerequisite must not
silently become host-network execution.

The historical scheduler uses duration-aware balancing and previous
assignment reuse. Do not hardcode the old 153/186-job inventories,
worker counts, durations or exact scheduling algorithm as current
performance. Inspect current Shard scheduling source and run reports
for the actual inventory and timing. Logical jobs are claimed through
the supervisor; a claim, start record and receipt establish distinct
facts, not magical exactly-once external side effects.

## 4. Verified operator commands

Examples use Gesso's current public dispatcher and the inspected Ygg
CLI. Check the installed executables' help before using a newly added
option.

```sh
bb test -n 6
bb test:quick -n 1
bb test:jvm -n 6
bb test:formal -n 4
bb test:node:browser -n 2
bb test -n 6 --timeout 15m --soft-timeout 5m --timeout-factor 2

ygg help
ygg model -n 4
ygg gesso.model -n 4
ygg test test/gesso/model/command_test.clj -n 1
ygg status --edn
ygg tail --workers
ygg report --edn
ygg explain
ygg jobs --all --sort duration
ygg timeline --summary
bb test:failed -n 6
```

Namespace selection recursively selects the appropriate JVM namespace
family. Path selection is not an arbitrary shell expression. For a
specific prior run use the documented --run RUN option on supported
inspection commands instead of assuming latest identifies the failure.
Use ygg tail --once for a non-following snapshot. The equivalent lower
level ordinary launch is shard run --workers N with optional
--scope SCOPE, --namespace NS, or --path TEST-PATH. Generic inventory
and assurance-run modes have their own contracts.

bb test:failed delegates to ygg failed; it selects jobs without a
validated pass from a completed prior run, not a fresh full-suite
pass. Preserve the originating inventory, source identity and
selection. Do not convert a retry subset into proof that every original
job ran successfully against changed source.

For a failure, inspect ygg explain, the full worker/namespace log,
the receipt and timing/claim status. The fact that a job is listed
under a worker or printed a clojure.test summary is not a successful
terminal receipt. If the test passes in isolation but fails in the
whole suite, retain both observations and examine shared process state,
test-order dependencies, asynchronous cleanup and contention. Do not
remove or disable the failing test.

## 5. Hard and adaptive soft deadlines

The actual src/shard/timeout_policy.clj validates duration strings
with descending distinct h, m, s, ms units, greater than zero and no
more than 24 hours. --timeout overrides the selected job hard deadlines.
--soft-timeout enables a minimum elapsed time for an adaptive operator
prompt. --timeout-factor requires --soft-timeout, defaults to 2,
and accepts a finite exact decimal greater than one.

The effective rule is:

```text
soft = ceil(max(minimum, factor * latest compatible normal duration))
prompt eligible iff compatible history exists and soft < hard
```

The validated normal baseline is a previous passed or failed completed
job, not a guessed scheduler estimate, no-history fallback, timeout
or missing-result age. Timing provenance is retained. Examples with
15m hard, 5m minimum, factor 2:

| Previous normal duration | Adaptive behavior |
| --- | --- |
| 2m | Prompt eligible at 5m |
| 4m | Prompt eligible at 8m |
| 10m | Hard deadline precedes the 20m soft threshold; no prompt |
| No compatible history | No adaptive prompt; hard deadline still applies |

Without a terminal the soft threshold is advisory, not automatic
cancellation. A prompt permits the operator to choose whether to
abort the identified job. The hard deadline is not paused or
overridden merely by a pending prompt. Consult the actual prompt
broker and teardown contracts before modifying this machinery.

The normal Gesso runner has a 30-minute JVM and browser wall-clock
limit and a 10-minute real-browser integration limit at the reviewed
source. These are child-process constraints, not necessarily the same
as a Shard outer job deadline. A Shard override does not automatically
rewrite independent internal watchdogs. A timed-out JVM session is
not safe to reuse simply because it had printed a result.

Do not use ordinary timeout overrides to change a frozen native
qualification selection. Its run-binding and manifest must retain
the required original policy. Inspect assurance-selection.clj for
the exact admitted options.

## 6. Recovery, logs and timing custody

Ygg operator recovery (run from the application root):

- ygg clean is non-interrupting and refuses active locks; preserves run
  history and the source snapshot.
- ygg reset deliberately cancels scoped coordinator/worker processes
  and removes verified active worker resources. Use only when intended.
  The inspected reset documentation requires its companion
  reset-processes.py, Linux pidfds, Python 3.9+ and Linux 5.3+, same
  launching user and the existing sudo -n ZFS policy.
- Inspect ygg status --edn after recovery. Never manually unlink
  locks, recursively/forcibly destroy datasets, or delete an active
  .ygg tree to bypass a refusal. Recorded clone GUIDs, source origin,
  mountpoints and actual process/lock ownership matter.

The reset operation preserves .ygg/runs and interrupted runs remain
incomplete. Unknown holders, unverified datasets, busy mounts and
inconsistent origins remain explicit blockers. If a snapshot identity
changed, first check for an active coordinator and actual workspace
state instead of assuming the code is defective. Preserve records
before cleanup; managed assurance custody can impose stricter retention
than ordinary test runs.

Use the validated execution-outcome evidence, not simply a wall-clock
guess. The reviewed reset/timing document distinguishes:

| Outcome | Meaning |
| --- | --- |
| :completed | Terminal pass or failed assertion receipt |
| :timed-out | Explicit validated timeout receipt/evidence |
| :execution-error | Validated execution error |
| :blocked | Not executed because a prerequisite failed |
| :unresolved | Claimed without established terminal result |
| :not-started | No claim/result |

The dispatch start record represents intent, not proof the process ran.
An unresolved claim older than its deadline is not automatically a
confirmed timeout. Validated normal results and some explicit timeout
observations contribute duration history even in an incomplete run;
warm-start schedule eligibility is a separate condition. At the
documented implementation the timing window considers the latest 64
run directories and at most eight valid positive samples per job.
Verify actual current code if changing scheduling; a soft-timeout
baseline has different eligibility from occupied-time estimates.

Run logs, reports, claims and evidence must keep their actual run
identity. Do not copy a successful receipt into a failed basket or
replace an original record to make a report green.

## 7. Formal, static and physical opt-in lanes

The ordinary full test gate does not include every optional check:

| Task or workflow | Actual scope |
| --- | --- |
| bb test:typed | Source-backed Typed Clojure checks plus selected shared admission regression |
| ansatz-assurance.yml | Pinned Ansatz pilots and adjacent rule regressions |
| lean-qualification.yml | Official pinned Lean S0/S1 exact-subject theorem and negative controls |
| bb test:outbox:aleph | Opt-in real Aleph listener qualification |
| bb test:outbox:browser:preflight | Can real Chromium navigate to local probe? |
| bb test:outbox:browser:readiness | HTTP/SSE/XTDB readiness without Chromium convergence |
| bb test:outbox:browser | Strict actual Chromium EventSource/HTMX/DOM convergence |
| bb test:session:browser | Actual session/CSRF Chromium + Aleph + XTDB gate |
| claim-reservation-qualification.yml | Hosted fresh Claim browser/installed HTTP lanes |
| bb qualify:operational | Separate full native managed Operational attempt |

The opt-in bb tasks are not all dispatch-based; do not assume -n or
timeout options work for every command. Read the actual task definitions.
The exact CI workflows run on application-assurance (or explicit
workflow_dispatch) with task-specific path filters. The source snapshot
workflow is only acquisition, not a test gate.

Typed Clojure and Ansatz workflows select Java 21; official Lean and
Claim qualification select Java 25 at this baseline. The environment
and pinned toolchain are lane-specific. Use the actual deps.edn aliases;
do not merge :formal, :typed, :ansatz, :dev and integration classpaths
into a generic compiler invocation. The extra Recife/p5 externs are
not appropriate in Closure builds. For explicit manual diagnosis record
the command and selection actually executed.

Use GESSO_CHROMIUM to select an executable when necessary; the ordinary
runner validates it and otherwise searches installed browser commands.
The real browser must navigate, load exact assets and satisfy actual
physical postconditions. A browser executable and a successful version
command alone are insufficient. GESSO_BROWSER_TEST_NAMESPACES and
GESSO_BROWSER_DIAGNOSTIC enable selected diagnostics under the runner's
checks; do not represent such a run as the full browser gate.

A historical Chromium wrapper, --no-sandbox workaround or larger JVM
stack may be helpful when diagnosing local resource policy, but neither
is an automatic permission to weaken a qualification's confinement or
toolchain. Inspect actual errors and use the approved host profile.
A browser navigation refusal is blocked physical evidence, not a
semantic Node substitute.

## 8. Native managed Operational attempt

The actual script/qualify_operational.sh is the authoritative launcher.
It accepts bb qualify:operational [-n N], defaults to six workers,
and supports --help. It requires git, java, clojure, bb, shard, ygg, zfs,
tar and tee, the actual clean repository root including no untracked
files, Java 25, and explicit confirmation of the reviewed native
confinement and five actual observer families: JVM, Typed, formal,
Aleph and Chromium. Never confirm prerequisites on behalf of an
unobserved environment.

At this source the launcher:

1. Creates an ignored unique target/gesso-operational.* records
   directory with restrictive umask, plus a distinct bound Claim
   runtime artifact location.
2. Builds the reviewed release artifact and freezes the exact request
   and selected Operational job inventory (seven job categories).
3. Binds the plan to actual clean checkout and wrapper JVM, prepares
   the managed inventory, and captures separate Node and browser
   compiler inputs.
4. Independently checks the 18 unique expanded jobs and matching
   reviewed compiler bases; rechecks HEAD and cleanliness.
5. Dispatches shard run --workers N --assurance-run RUN.edn and keeps
   both process and log pipeline outcomes.
6. Identifies the one explicit matching retained .ygg/runs basket
   from the supervisor's SHARD RUN line, verifies its manifest, and
   collects only when the supervisor's exact retained/stopped
   evidence and exit status meet the launcher contract.
7. Retains attempt, launcher, collection and archive diagnostics
   even on failure. The archive is a diagnostic copy, not original
   native custody.

Do not substitute the latest symlink for the explicitly bound basket.
Do not clean the retained managed basket before collection and
qualification custody permit it. If automatic collection refuses,
confirm actual worker termination and use the exact printed
collection command and binding. Do not fabricate a stopped marker.
A collected attempt is not automatically admitted, qualified or
authorized for release.

Related real bb entry points (inspect their actual argument contracts):

| Task | Role |
| --- | --- |
| assurance:plan | Freeze selection, no execution |
| assurance:shard-config | Export unchanged plan enumeration config |
| assurance:bind-run | Bind frozen plan to clean checkout and JVM |
| assurance:run-config | Export run-bound standalone Shard config |
| assurance:managed-inventory | Export prepared managed jobs |
| assurance:managed-manifest | Compare default-timeout managed inventory |
| assurance:run-shard | Independent standalone clean-checkout execution |
| assurance:run-narrow-shard | Selected diagnostic controls, not qualification |
| assurance:collect | Correlate stopped run and evaluate original controls |
| assurance:retry | Recover partial selection from ordered collected attempts |
| assurance:compare | Diagnostic comparison of historical results |

The separate dedicated Operational issuer, installation/activation
and completion decisions are described in application-assurance-context.md.
Use actual required source, provider, runtime and product evidence.
The presence of this launcher or a successful hosted matrix does not
establish native qualification or Gesso release readiness.

## 9. Offline dependencies and available tools

The original Gessoskill tar includes cljtools/bb,
cljtools/clojure-void.tar.gz and cljtools/cljs-deps.tar.gz.
The ordinary context artifact intentionally excludes them. Their names
do not prove they contain current resolved versions or a complete,
compatible classpath. Leave the binary repository contents unchanged.
When needed, obtain the exact supplied archive or authorized Library
file, inspect its format, contents, source identity and SHA-256, and
safely extract to an isolated directory. Reject traversal, unsafe links,
unexpected executables and unsuitable platform/architecture. Do not
run an unreviewed executable merely because it was bundled.

Gesso has a maintained dependency exporter, script/extract_deps.clj.
The default resolves :dev:test; for current separate lane bundles
the exact supported invocation is:

```sh
bb script/extract_deps.clj --selected-lanes --output /path/to/gesso-deps.tar.gz
```

Run from a real checkout with the required CLI and dependency access.
--selected-lanes is strict and mutually exclusive with --aliases.
For a single explicit alias combination use --aliases ALIASES --strict.
This exporter is for the maintainer or an authorized suitable host,
not a request to rebuild cljtools. It packages dependencies and
metadata, not original application source.

Use metadata/lanes.edn and each lane's independent relocated classpath
in metadata/lanes/ (verify exact format in the exporter). Match the
archived dependency declarations to the source, ensure no missing
entries, preserve order and resolve project-local roots in the actual
source workspace. Do not concatenate all JARs or replace the
classpaths with one guessed superset. Distinguish a relocated classpath
from actual fresh tools.deps resolution, executable artifact identity
and qualification of loaded dependencies. An offline diagnostic does
not become native qualification by copying the expected receipt.

Historical doc/qualification-v3388.md describes a useful real example:
separate lanes enabled a quick regression, advanced Claim compile
and paired HTTP/XTDB diagnostic on an archive export, while the
official integrity entry and real Chromium navigation were blocked.
That record is tied to v3387, not current test status. Read it and
the actual exporter when preparing offline work.

Current environment observation during M12: Java 21.0.12.1,
Node 22.16.0 and Chromium 144.0.7559.96 were found; bb, clojure,
Fish, ZFS, bwrap, ygg and shard were not found on PATH. The verified
source and original Gessoskill tar were available, but the binary
bundles were not unpacked or executed. No native or ordinary test
gate was attempted. Recheck capabilities in every new conversation;
do not assume this environment or these versions persist.

The hosted script/prepare_qualification_deps.sh retries dependency
preparation for three named alias lanes only on a specific Maven
Central 429 failure, recording each attempt. It does not retry
compiler or acceptance failures. Preserve this distinction when
diagnosing network-limited work. Do not claim that offline dependency
resolution succeeded merely because some artifacts exist.

## 10. Report evidence and preserve independent acceptance

For every executed check record:

- Original requirement, exact source and selected gate/namespace/job.
- Invocation, environment, dependency/artifact identity and scope.
- Actual process exit, counts, durations and relevant validated receipt.
- Positive case and intended negative controls where required.
- Failure cause, missing tools, incomplete coverage, residual premises
  and precise unrun gates.

Use statuses appropriate to the evidence: passed, failed, incomplete,
unavailable, unsupported, skipped, stale, missing; unresolved native job
state is not a test verdict. A failure of an intended negative control
must have the expected reason. A printed pass summary with nonzero
exit or timeout is not successful completion. Do not describe a
historical checkpoint, tool source inspection or a generated plan as
a newly executed test.

R5.1 11.05–11.06 require a source-derived original requirement
denominator, exact subject and scope, machine-readable root evidence,
and separate release decisions. 12.13–12.14 require the first actual
enforcing boundary, permitted positive behavior, independent falsifying
neighbor and residual premise. Keep ordinary regression evidence,
proof/checker evidence, physical execution, product acceptance and
release eligibility distinct. A successful narrow run is useful
without claiming stronger results; preserve it for its actual subject.

## 11. Review provenance and limits

M12 inspected Gesso application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94 (bb.edn, test runner selection,
prepared inventory and limits, integrity, dependency exporter,
qualification scripts and hosted workflow, historical v3388 checkpoint);
Ygg main c23a04aabfc513b746d239b60cd9cce56b09895d (operator CLI, Shard
usage, timeout policy and reset/timing documentation, source inventory);
and Gessoplan r5.1 fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893
(11.05, 11.06, 12.13, 12.14). Verified the available local tool names
and original archive member names. This is a source-grounded guide,
not a full Ygg scheduling/teardown audit, test execution, live installed
tool verification or provider/native qualification. Historical SHAs and
environment observations are provenance, not future retrieval defaults.
No Gesso, Ygg, Shard or cljtools implementation was modified.
