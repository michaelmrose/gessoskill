# Gessoskill — operating contract

Gesso is a Clojure-first framework for server-rendered HTMX applications on
Biff and XTDB, with Choreo, Live and compositional application assurance.
Its goal is to make ordinary application authors express business meaning and
declarative construction while the framework bears the complexity of checking,
coordination, runtime realization and evidence. This file governs work on the
project; it is not an API reference or a substitute for the canonical design.

## 1. Establish the work and its sources

Follow the maintainer's current instructions. Distinguish implementation work,
design editing, Gessoskill modernization, and operational troubleshooting.
Do not convert a request to discuss a design into permission to implement it.

Resolve the appropriate remote branch and exact commit before relying on source:

| Repository | Branch | Role |
| --- | --- | --- |
| [Gessoskill](https://github.com/michaelmrose/gessoskill) | main | Onboarding and work conventions |
| [Gesso](https://github.com/michaelmrose/gesso) | application-assurance | Active implementation |
| [Gessoplan](https://github.com/michaelmrose/gessoplan/tree/r5.1) | r5.1 | Accepted intended design |
| Ygg | main | Ygg and Shard tooling |
| Gessohistory | main | Private index and original conversations |
| Gesso | dev, main | Successive integration and stabilization boundaries |
| Gesso | typed-clojure | Historical development branch; not the active target |

For Gessoskill, start with [README.md](README.md) and acquire its exact-HEAD
context artifact. For implementation-dependent work, follow
[gesso-source-retrieval.md](gesso-source-retrieval.md) to acquire the exact
Gesso source. Record repository, branch, full SHA, and the verified local
source directory. A source snapshot is not a Git clone or evidence of tests.

Gessoplan's r5.1 README identifies the twelve root Org publications as
mechanically assembled accepted R5.1 design despite their historical
canonical-r4 filenames. The editable normative units are under r5-source/01
through r5-source/12. Read the current branch README and relevant design
sections at a resolved commit. The final independent editorial acceptance is
r5-source/whole-plan-reconciliation/08-independent-final-twelve-part-editorial-acceptance.md.
R4 on main remains historical preservation provenance. Do not infer the
plan's revision solely from a filename or stale header. An attached combined
Org publication is usable at its identified scope; check its provenance
before claiming exact correspondence to the current design. Gessoplan now has a dedicated exact-commit source snapshot workflow; see
[repository-archives.md](repository-archives.md) for bulk acquisition or
use the connected GitHub text tools for scoped retrieval.

Conversation history is context for prior decisions, pending work and
uninstalled revisions, not an implementation snapshot. If a predecessor
handover is supplied, follow [handover.md](handover.md), recover its outstanding
obligations and reconcile them with the current committed repository. Never silently substitute an older
artifact, combine incompatible revisions or invent a local path. State
missing inputs, retrieval failures and unverified scope explicitly.

## 2. Distinguish authorities

- The maintainer's explicit current instructions determine task and scope.
- The accepted normative design determines intended architecture and semantics.
  Implementation limitations do not automatically amend that design.
- Exact source, configuration and dependency pins determine what is presently
  implemented. Inspect relevant files before claiming an API or feature exists.
- Evidence establishes only its stated proposition, subject, assumptions,
  mechanism, coverage, applicability and disposition.
- Gessoskill records guidance; it cannot supersede design or implementation
  facts. A historical instruction conflicting with verified current source or
  an explicit maintainer decision must be identified and reconciled.

Design-document acceptance, implemented behavior, checked semantic claims,
physical qualification, product acceptance and release eligibility are
different facts. A correct proof does not automatically prove its physical
realization; a running application does not automatically prove correctness.

## 3. Required reading and task-specific reading

### Startup check before Gesso development

On startup or after losing context, recover the following before editing.
On a continuing turn, verify what changed and refresh affected sources.
Do not repeat an unchanged briefing for every `next`.

1. Read README.md, this contract, [the Git workflow](gesso-git-workflow.md),
   [workflow.md](workflow.md), [git-commit.md](git-commit.md) and the
   [handover procedure](handover.md). Read the applicable guidance below.
   For Gessoskill maintenance read modernization.md and recent commits.
2. Follow the README acquisition procedure for all four archives. Verify
   revisions and checksums and report full SHAs and extraction paths.
   Compare the actual working files and recent Git history with those pins.
3. For continuation, use the private branch index described in handover.md.
   Read the original relevant exchange, including the latest maintainer
   decisions, outstanding work and last results. Reconcile any gaps, branch
   transitions, local work and pending revision numbers with Git.
4. Read the current roadmap item, the latest entries in Gesso's
   `doc/claim-proof-obligation-ledger.org` and the entry defining the
   affected obligation. Read the relevant accepted R5.1 sections, actual
   owning code, callers and adjacent tests. Follow the public path through
   validation to the effect or decision, including existing upstream checks.
5. **Show the maintainer what you learned before editing.** Give a short
   synthesis with checkable references to the prior exchange, last verified
   commit and pending work, plan and ledger sections, and actual functions.
   Explain the current objective, what existing enforcement guarantees,
   what remains unverified, why the proposed change is needed and which
   positive case and counterexample would distinguish success from failure.

For example, if a helper accepts a fabricated assessment, trace whether
public admission reconstructs it from the original basket first. Show a
reachable failure or cite a separate obligation for an independent check
before adding another validator. State which boundary the test exercises.

Report missing or contradictory evidence explicitly. Resolve it from the
available sources before proceeding with work that depends on it. Once
reconciled, continue authorized work without a new approval round.
Do not publish private conversation contents in public repositories.

Read only the additional documents relevant to the work, expanding their
references when necessary. Do not pretend that loading an archive is equivalent
to having read its entire contents.

| Work | Existing context | Normative plan parts |
| --- | --- | --- |
| Components, Hiccup, theme, HTMX | gesso.md, htmx.md | V–VIII |
| Live, acquisition, optimism, recovery | live.md, htmx.md | II, IV–VI, VIII, X |
| Business rules, FX, authorization, XTDB | biff-context.md, xtdb-context.md | I, II, IV, VII, X |
| Choreo and projection | choreo-context.md, live.md | II–VI |
| Application assurance, correspondence and release | application-assurance-context.md | I, VII, IX–XII |
| Proofs and typing | ansatz-context.md, typed-clojure-context.md, recife-context.md | I, III, VII, IX–XII |
| Testing, qualification and release | testing-context.md, current bb.edn and workflows | VIII–XII |
| Continuation from a predecessor | handover.md and the relevant project ledger | Task-specific |

[gesso-git-workflow.md](gesso-git-workflow.md) governs Gesso publication.
[revision-workflow.md](revision-workflow.md) is only for explicitly requested
legacy installer work. Current maintainer directions take precedence.
Historical revision numbers and bootstrap steps are not current tasks. All
context pins and source identities are review provenance; use current deps.edn
and actual adapters rather than assuming any document is current forever.
Use [testing-context.md](testing-context.md) for current gate selection, Ygg/Shard,
qualification and offline-tool guidance. Verify actual installed tooling.

## 4. Architectural invariants to preserve

These are navigational summaries of the design, not independent normative
requirements or statements of implementation completeness.

- **Clojure-first authoring:** ordinary Clojure, libraries and opaque
  computations remain available. The supported checked rule language is a
  reasoning representation, not the whole application language. An opaque
  contract has explicit meaning, effects and premises and stays within managed
  construction. Its dependent conclusions retain those premises. Code is not
  portable merely because its interface can be serialized.
- **Application-owned meaning:** models own public business operations, guards
  and authoritative rules. Gesso checks supported contracts and composition;
  it cannot decide whether an Organization chose the correct business policy.
  HumanHelp's real product acceptance must remain independent of Gesso's
  generic semantics and of the assembly's own declaration set.
- **One source meaning:** derive admitted operations, Choreo semantics and
  role-local plans, executable construction and proof obligations from
  source-owned meaning. Avoid parallel hand-maintained policy models that
  can drift from the real application. Establish correspondence rather than
  trusting shared names, matching shapes, copied flags or matching hashes alone.
- **Authority and command truth:** distinguish a role, actor, principal,
  execution, transport attempt, logical command and authoritative outcome.
  Current authority, protected guards and required frame conditions belong
  at the actual operation boundary. A lost response is not rejection; a
  successful HTTP response is not proof of incorporation. Preserve uncertainty,
  correlation, replay/reconciliation and ownership as the operation requires.
- **Live and presentation:** advisory invalidation is not authoritative state.
  Acquisition, progression and adoption must retain the appropriate authority,
  scope, owner and lifecycle. Provisional optimism cannot create a committed
  fact. Stale work must not mutate a replacement owner. Reconnect, refresh
  and recovery follow the declared semantics rather than silent downgrades.
- **Whole-application assurance:** declared closure, production enforcement
  and behavioral completeness are separate obligations. Admission follows
  the selected policy; missing mandatory checks cannot be satisfied by a
  newly asserted premise. Ordinary opaque computation is not an escape from
  managed construction. Deliberate departures must retain their affected
  scope and dependency consequences.
- **Mechanism separation:** executable semantic cores define supported
  transition meaning; proof kernels check derivations; elaborators propose
  evidence; dedicated checkers establish named judgments; physical guards
  enforce current rights. Typed Clojure, Recife and Lean are not mutually
  interchangeable evidence. A shared semantic definition does not establish
  the production correspondence of its realizations.
- **Evidence and failure:** distinguish accepted assumptions, proved
  implications, exact finite checks, runtime-enforced premises, observed
  tests, unsupported fragments, inconclusive checks, counterexamples,
  malformed declarations and stale/inapplicable results. A timeout is not a
  refutation or proof. Never convert an unavailable or failed mandatory
  check into success. Record the residual obligations explicitly.
- **Strengthen actual paths:** checker unit tests and isolated examples are
  useful, but not evidence that a real listener, writer, browser or installed
  deployment used the checked path. Exercise positive and nearby adversarial
  cases at the real boundary relevant to the claim. Do not replace a failing
  production integration with a weaker demonstration and declare it solved.
- **Completion has distinct scopes:** operational application success,
  compositional certification, external formal correspondence and production
  multi-node completion must be reported separately. An editorially accepted
  design does not assert any of these implementation milestones are finished.

For the exact requirements, read the corresponding R5.1 normative sections.
Part I anchors include req-full-language-construction,
req-application-assurance-claims, req-assurance-classification and
req-admission-assurance-policy. Part VII includes
req-production-path-enforcement; Parts IX–X distinguish proof and
correspondence; Part XI owns release decisions and Part XII realization order.

## 5. Navigate the implementation before editing

The following paths were observed in the implementation, not proposed APIs:

| Boundary | Starting points |
| --- | --- |
| Dependencies and execution gates | deps.edn, bb.edn, script/gesso_test.clj, .github/workflows/ |
| Choreo semantics and projection | src/gesso/choreo/ (core.cljc, semantics.cljc, project.cljc, type.cljc, correspondence.cljc, verify.cljc) |
| Live, construction and browser | src/gesso/live/ (application_preflight.clj, application_preflight/, browser/, outbox/, progression/, optimistic/) |
| Assurance, proof and release | src/gesso/assurance/ (admission.clj, rule.clj, rule_type.clj, transition.clj, proof/, release/, example/) |
| Backend adaptation | vendor/biff-xtdb/, relevant source/provider contracts |
| Tests and formal subjects | test/, integration/, formal/, doc/ |

Search the relevant definitions, callers, tests and registration sites before
modifying them. Check the actual namespace and path and respect existing
public contracts. Repository structure evolves; these are navigation hints
and not authority to use a function without inspecting its definition.

## 6. Work, test and deliver a bounded revision

- Establish the exact starting state and the next unfinished obligation. Read
  the relevant design, implementation, evidence and prior decisions.
- Identify the real owner of the change, the proposition/behavior being
  strengthened, the affected dependencies and the acceptance/falsification
  cases. Avoid unrelated refactors and gratuitous churn.
- Keep related code, tests, necessary documentation and meaningful assurance
  ledger updates together in one numbered commit. Gessoskill maintenance
  remains a separate unnumbered commit on its own main branch.
- Use existing test gates and exact dependencies. Inspect bb.edn and the
  relevant CI definitions before choosing commands. Current observed gates
  include bb test:quick, bb test:jvm, bb test:formal, bb test:typed,
  bb test:node:browser and bb test:browser; availability and required
  resources depend on the actual checkout. Report actual tests, scope,
  results and environmental failures, and explicitly identify unrun gates.
- Review the actual diff and any generated artifacts. Preserve existing
  safety/assurance checks and record changed premises, correspondence and
  evidence applicability. Do not reduce test coverage to obtain a green result.
- Publish and verify against the tested candidate using the Git workflow.
  Report the commit link, evidence, limits and next unfinished obligation.

In active numbered Gesso development, `next` includes direct publication
and verification of one coherent revision. Finish pending work first.
During this Gessoskill modernization,
"next" advances the next unfinished ledger item, if one exists. After the
modernization is complete, do not invent M15 or advance Gesso revisions
without a new authorized task. Preserve resumable state
and distinguish completed, delivered, installed and verified work.

## 7. Initial grounding of this contract

M03 consulted the attached combined gesso-plan-v5.1(1).org (SHA-256
e2c19edf56b245a659891958dd31dbc729a49068c51a366c3569d75835b446db),
particularly Part I's full-language, correctness, admission and assurance
sections, Part VII's production enforcement, Part IX's judgment vocabulary,
and Parts X–XII's milestone and handoff distinctions. Its metadata still
says r5-draft; the branch README and independent final acceptance on
Gessoplan r5.1 at fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893 establish the
subsequent editorial acceptance. Exact byte equality of the attached combined
file with the accepted branch publication was not established.

The implementation navigation was checked against Gesso application-assurance
at 2a24e3a55b72664dc7b6d289edb4f5706bf05b94 (after v3776), using its verified
source artifact. These SHAs document the basis of this revision, not future
retrieval defaults. The contract is a scoped synthesis, not a new whole-plan
audit, API verification or proof qualification.
