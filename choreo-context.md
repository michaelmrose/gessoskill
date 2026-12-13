# Gesso Choreo — architectural and implementation context

Choreo is Gesso's global semantic description of distributed coordination,
projected into independently executing role-local machines. Its purpose is
to make distributed behavior inspectable, admissible and amenable to
correspondence checking without making application authors implement a
second handwritten protocol or formal model.

Read [SKILL.md](SKILL.md) first. This document describes the intended R5.1
contract and the presently implemented portable Choreo layer separately.
Consult [biff-context.md](biff-context.md) and [xtdb-context.md](xtdb-context.md)
for authoritative model execution, [live.md](live.md) for Live/browser
integration (subject to M10 modernization), and the proof/typing dependency
notes for the distinct verification mechanisms. The dedicated whole-
application assurance context follows in M09.

## 1. The global description is the semantic source

R5.1 Part III defines a choreography involving N roles, from which N
role-local machines are projected. The global machine is the specification
of their permitted interaction; it need not run as a second centralized
orchestrator beside them. Runtime actors instantiate projected roles under
admitted bindings. Many independent executions may use the same source
choreography and share authoritative domain state.

The goal is one source meaning, not one process or one global runtime
value bag. Ordinary Clojure remains available for calculations, models,
effects and rendering under explicit contracts. The portable coordination
vocabulary is not the entire application language, nor an automatic
translation of arbitrary Clojure into a proof language.

Separate these subjects:

- Authored global semantic source and public operation contracts.
- Executable global transition semantics.
- Verified source and compiler-derived role-local plans.
- Independently executing local machines and their admitted events.
- Actual installed host, transport, model writer and browser realization.
- Checked correspondence and evidence applicable to those exact subjects.

Producing a plan establishes neither that the deployed participant ran
it nor that an arbitrary physical callback realizes a valid semantic
transition. Correct projection also does not isolate simultaneous
commands against the shared database. Domain invariants and atomic
guards govern that shared state.

## 2. Identity, knowledge and authority

R5.1 Part II (particularly 02.04, 02.09) defines distinct identities.
The actual gesso.choreo.identity namespace supplies portable role
keywords and tagged identities for the following categories.

| Identity | Meaning |
| --- | --- |
| Role | Static protocol position, not a credential |
| Principal | Semantic/security identity whose authority is exercised |
| Actor | Concrete semantic participant on whose behalf behavior occurs |
| Authority | Logical source entitled to establish the relevant authoritative fact |
| Host | Runtime/deployment participant instance |
| CommandId | One semantic command or intention |
| ExecutionId | One concrete execution attempt |

A raw identifier reused across categories does not make the identities
equal. The implementation also provides wire encoding/decoding and
explicit bindings; inspect its exact supported encodings. Tagging and
Malli shape validation are not authentication, authorization, tenant
isolation, proof of transport integrity or portability of arbitrary raw
values. The static role label selected by a browser cannot bind a
trusted principal or confer business permission.

An execution and its command have different lifetimes. A replacement
execution may retain an admitted logical command identity without
inheriting the old execution's resources. Distinguish transport attempt,
resource/target incarnation, deployment compatibility and observation
basis from all of the above. R5.1 describes richer identity relationships
than those implemented merely by the portable identity constructors.

A role's usable knowledge is scoped and justified, not whatever appears
in the global state or another actor's map. Knowing the submitted Request
ID does not imply knowing its existence, status, authorization or current
basis. Two tabs of one principal do not share knowledge automatically.

The actual gesso.choreo.knowledge namespace represents immutable
role-local facts with provenance:

| Provenance | Meaning |
| --- | --- |
| :input | Role entry fact |
| :communicated | Declared participant communication |
| :authoritative | Trusted public operation result or admitted authority observation |
| :derived | Named derivation from established facts |
| :asserted | A named source asserted the value, without automatic authority |

Only declared semantic fields enter communicated knowledge. Open
payloads do not make every transport field a fact. Re-establishing a
value can add provenance; replacing an authoritative basis requires a
progression witness supplied by the layer owning basis ordering. Arrival
order, a copied basis token or generic replacement are insufficient.

The implementation has a concrete knowledge vocabulary and analyses;
the full R5.1 judgment additionally binds proposition, subject, scope,
temporal/query context, provenance and premises. Do not equate a key
in a role-local store with proof of an arbitrary domain proposition or
claim that a browser actually obeyed the machine.

## 3. Actual portable authoring and semantic language

At the reviewed Gesso commit, src/gesso/choreo/core.cljc exposes an
ordinary Clojure-data authoring API; semantics.cljc independently owns
the executable global meaning. The supported global vocabulary is
exactly these six operation kinds:

| Global kind | Meaning |
| --- | --- |
| :local | Role-local work, with declared required values and closed outputs; no hidden authoritative transition |
| :authoritative | Invocation/result of a named public authoritative semantic operation; not the name of an internal FX state, route or SQL function |
| :branch | Deterministic choice by a role on an established semantic value |
| :communicate | One semantic communication from a participant to another |
| :await | Role-local environment event, optionally with an explicit authoritative observation contract |
| :return | Global terminal outcome |

Communication contracts have required, optional and correlation keys;
correlation keys are required. Payloads are closed unless explicitly
open. Event contracts distinguish declared semantic data from explicitly
allowed open adapter data. Participant delivery is not an environment
event, even if their keywords happen to match. A declared authoritative
observation identifies authority, observation and required basis field;
it does not grant trust to an arbitrary caller supplying those fields.

Use the actual constructors local, authoritative, branch, communicate,
await, return and ->choreography. Inspect arities and tests before
authoring new source. The following is the opening of the actual
test/gesso/choreo/reference_approval_test.cljc fixture, shortened to
illustrate the constructor shape:

```clojure
(choreo/->choreography
 {:name :reference/approval
  :initial :prepare
  :states
  {:prepare (choreo/local :approver :approval/prepare :submit
                          {:outputs #{:request-id :decision}})
   :submit (choreo/communicate :approver :server :approval/submit :record
                               {:via :http
                                :required #{:request-id :decision}})
   :record (choreo/authoritative :server :approval/record :observe
                                 {:requires #{:request-id :decision}
                                  :outputs #{:approval-status
                                             :approval-version}})
   ;; The original fixture continues with reviewer observation,
   ;; branching, local presentation and global return.
   }})
```

This incomplete excerpt is not a runnable choreography. Use the original
complete fixture for a working example. It continues with an explicit
reviewer :await contract naming :approval/model, :approval/current
and :observed-basis, then branches on the observed status. That test is
a portable semantic example, not proof of a real approval transaction.

## 4. Operation types, construction and admission

R5.1 03.07 and 03.10 define a choreographic operation type as a richer
contract than an ordinary A -> B function type. It specifies distributed
entry and valid continuations. The intended judgment joins:

- Value/presence schemas and evolving values with their observation scope.
- Roles, trusted principal/authority bindings and entry knowledge.
- Provenance, agreement and permitted derivations.
- Required resources, public model operation interfaces and effect rights.
- Semantic outcomes, provisional permissions, recovery/continuations.
- Compatibility requirements for suspended executions and deployments.

Derive control flow and value-flow obligations from the authored
choreography; do not manually duplicate every branch in a second operation
type. Public model operations own dynamic guards and authoritative effects.
The operation interface exposes its external commitments; it does not
fabricate business authority or a parallel implementation.

The existing gesso.choreo.type namespace is a portable Malli-backed
value-shape layer, with compiled named schema validators and semantic
identity/envelope helpers. It expressly does not establish trusted
principal, authority, basis progression, knowledge, model legality or
projection refinement. Gesso's wider checked rule and assurance machinery
supplies other judgments. Do not describe the current Malli schemas as
the entire R5.1 operation-type system, or assume arbitrary dependent,
linear or refinement types are implemented simply because the design
contains related obligations.

Distinguish operation existence, structurally admissible use at a
program point, rendered affordance availability, current authorization
and physical enforcement. A rendered button is not a mutation grant.
The trusted model operation must re-establish mutable authorization
and protect its premises at incorporation. A missing required plan is
a construction defect, not policy unavailability. Statically detectable
malformedness or missing required bindings should fail at the applicable
construction boundary; dynamic conditions need typed outcomes and
declared recovery. An otherwise well-formed but wrong domain policy
remains a product correctness defect.

## 5. Verify and project from one source

gesso.choreo.verify performs structural validation, graph reachability
and terminal-path checks, and three related forward must analyses:
definite protocol-value availability, definite role-local knowledge,
and definite authoritative role knowledge. A definite fact is available
on every relevant incoming path. Required message/event fields can
establish facts at the appropriate role and edge; optional fields
are not guaranteed. Reassignment by an ordinary communication,
assertion or environment event must not silently retain an old
authoritative justification. Inspect verifier options and actual
analysis before adding a new language feature.

gesso.choreo.project emits one role-local plan per verified source.
The local vocabulary consists of :local, :authoritative, :branch,
:send, :receive, :await, :return. A global :communicate becomes sender
and receiver boundaries. Foreign local work disappears; foreign control
flow is traversed across possible continuations. Same-route receive
alternatives with overlapping admitted payload shapes are rejected
rather than left ambiguous at runtime.

The current projector tracks a foreign authoritative causal barrier:
later direct local work cannot proceed as if the preceding authority
step already occurred. A participant communication can resolve the
barrier; consult the exact implementation and reference observation
tests for admitted alternatives. Remote branches with distinguishable
receive alternatives can become a local receive gate. A role with no
remaining work may complete before the global return.

R5.1 03.15–03.16 describes a behavior-sensitive branch rule: a role
needs sufficient evidence before its first differing behavior, not
necessarily the original discriminator or a message on every branch.
Equivalent local behavior need not learn a private choice. Different
waiting, effects, outcomes, correlation, resource or causal behavior
can make otherwise similar branches distinct. Coarse trace equivalence
alone does not establish confidentiality.

A suitable authoritative reread, entry fact or supported derivation
may establish the precise required proposition instead of additional
communication. This is not permission to read present state as proof
of a historical command result. Check subject, causal predecessor,
temporal and disclosure scope. Treat the full intended branch/knowledge
analysis as a requirement; the current projector and verifier implement
specific supported checks, not a universal algorithm for all R5.1
constructions.

## 6. Role-local execution and external boundaries

gesso.choreo.machine consumes canonical compact ExecutablePlan data
and owns protocol state, local knowledge and event matching. It
does not perform HTMX, DOM work, network transport, authentication,
authorization or model writes.

| Machine state | Required external interaction |
| --- | --- |
| :waiting-local | Perform the local action; complete-local supplies declared results |
| :waiting-authoritative | Trusted adapter invokes public model operation; complete-authoritative supplies declared outputs |
| :waiting-send | Obtain pending message, validate/emit it, complete-send |
| :waiting-receive | Receive an admitted participant envelope via receive |
| :waiting-environment | Resume on admitted local event via resume-environment |
| :completed | No further local protocol work |

Read the actual function contracts: start, pending-action, awaiting,
complete-local, complete-authoritative, pending-message, complete-send,
receive, resume-environment and resume. The pure machine's successful
transition is not proof that an external effect occurred. Adapters
must establish effect completion at the required physical boundary.

The machine checks closed output and event/message contracts. A
declared correlation value must agree with already-known values and
same-named explicit identity bindings; an unknown correlation key
may be established by an admitted message. Ordinary environment
facts receive asserted provenance. An authoritative observation at a
different basis requires explicit accepted progression metadata; it
is policy evidence, not an ordinary event-data field or proof that
the event was physically acquired.

A local execution result, emitted send, actual delivery, receiver
consumption and global semantic occurrence must not be collapsed.
Likewise a machine's completion does not imply every role completed,
the model command committed, or physical resource cleanup succeeded.

## 7. Compiler artifacts and application assembly

gesso.choreo.project separates compiler projections and source/runtime
origin mappings from compact portable ExecutablePlan values. Production
locators are nonnegative integers; semantic source state IDs need not
equal those locators. Projection may skip foreign work and synthesize
receive or completion states. Check semantic continuation correspondence,
not raw state ID equality.

The JVM gesso.choreo.artifact layer produces sibling products from
one choreography: per-role ExecutablePlans and a non-executable
DiagnosticProofSidecar containing structural certificate information
and exact executable digests. The sidecar does not embed executable
plans; runtime does not need it. Attaching concrete correspondence
evidence requires reprojecting the same verified source and matching
the exact executable content. Do not let diagnostics introduce
runtime authority or a second source of semantic control flow.

gesso.choreo.preflight checks a registry of current executable plans,
logical keys, exact required-key agreement when declared, role
constraints and expected SHA-256 plan digests. It emits a closed
portable PlanRegistry for embedding. That is one registry gate, not
the whole-application admission decision. Gesso's broader Live
application_preflight and assurance namespaces own additional
construction, coverage, host and effect obligations.

R5.1 distinguishes executable identity, proof subject, implementation
dependencies and served asset bytes. Matching plan digest or compatible
version does not establish authenticated authority, deployment identity,
proof applicability or physical completion.

## 8. Structural proof vs behavioral correspondence

The current gesso.choreo.proof namespace checks five named structural
properties for an exact verified finite source:

- :projection-boundary-preservation-v1
- :projection-successor-preservation-v1
- :projection-completion-preservation-v1
- :projection-observable-origin-preservation-v1
- :projection-runtime-origin-preservation-v1

These check retained boundary contracts, semantic successor continuations,
local completion at global returns and origin mappings. They are not
a universal distributed refinement theorem or application certificate.
Inspect the current certificate version, exact subject and checkers.

gesso.choreo.realization is a deterministic portable multi-role harness,
not a deployed runtime. It runs independent projected machines and
queues exact envelopes emitted by a sender. Tests select results,
environment events, delivery order, drops and duplicates explicitly.
It does not automatically invent an authoritative result or arbitrary
forged transport envelope.

gesso.choreo.correspondence checks concrete lockstep and weak
realization witnesses against the independent executable global
semantics and projected realization. One supplied schedule is replayed.
Send/drop/duplicate advance the distributed harness; delivery is the
global semantic communication occurrence when the receiver consumes
the envelope. Weak replay permits distributed-hidden local/environment
steps to occur early and buffer until the global semantic position
is reachable. Authoritative operations and participant delivery retain
observable trace order. The observation alphabet is owned by semantics,
not independently redefined to make a comparison succeed.

A successful witness establishes the named concrete property for that
schedule. It is not exhaustive interleaving exploration, a theorem of
all schedules, live transport reliability, physical adapter correspondence
or liveness. Separate structural checks, concrete witnesses, exact finite
exploration, general refinement and installed execution evidence. Read
[recife-context.md](recife-context.md) for exploration limits.

## 9. Authoritative outcomes and provisional presentation

R5.1 Part IV 04.03 distinguishes four model outcomes. These meanings
are normative; inspect actual gesso.model.command-resolution and
the selected model/Live gateway before relying on a specific API
or assuming its full closure is established.

| Outcome | Intended meaning |
| --- | --- |
| :committed | Qualified affirmative evidence binds incorporation to the reported admitted submission/invocation |
| :already-incorporated | Compatible retained command record establishes historical incorporation; no second incorporation |
| :rejected | Binding-scoped authoritative terminal rejection/closure under the declared policy |
| :commit-unknown | Evidence does not establish a permitted definitive command disposition |

A failed preparation, authorization attempt or individual physical
transaction does not necessarily close the semantic command. Timeout,
lost response or a stale absent record cannot prove rejection.
A retained compatible record may establish incorporation without
identifying the winning attempt. Match operation, authority, principal,
canonical arguments and interface, not merely command ID; disclosure
still depends on current permission. Do not reconstruct historical
command truth from current Request status alone.

R5.1 Part V separates the command disposition, authoritative scoped
observation, provisional representation, actual installation, continuity
and prepared view capability. Optimistic presentation is a declared
local trajectory owned by an execution/target, not a database
transition. Its accepted/rejected/unknown presentation classification
is separate from authoritative outcomes. HTTP response, visual success,
advisory delivery and committed fact are different observations.

Never silently downgrade an optimistic operation to weaker semantics
because a plan or runtime contract is missing. A stale rollback must
not overwrite a newer owner. Clearing creator-local, Live/Refresh or
adoption obligations requires the evidence for that particular
scope; one installed card does not prove whole-board membership
or adoption. See the Live modernization for actual browser paths.

## 10. Lifecycle, durable waiting and recovery

R5.1 03.22 distinguishes short runtime executions from long logical
business workflows. A normal :await suspends a local execution.
A human-scale durable wait is model-owned pending state and a
declared discoverability/wakeup/recovery contract. Later executions
have new admitted identities and permitted entry knowledge. They
do not automatically inherit old machine resources or private
knowledge. Arbitrary in-memory continuation migration is not a
default promise.

For example, submission can establish a pending approval and
finish E1; an approver later starts E2, acquires current facts
and commits a guarded decision. The durable model fact links
the business workflow, not a permanently running browser/server
machine. Discoverability and meaningful permitted progress remain
separate from existence of a pending record.

R5.1 06.09 requires logical retirement to revoke old semantic
rights independently of physical cleanup, while preserving surviving
obligations under their new/current owners. An execution's timer,
send, target, restoration and rollback rights can be revoked
without cancelling the historical command. Late callbacks may
supply narrowly admitted cleanup evidence; they do not resurrect
the old private rights.

Unknown command reconciliation, Live/Refresh debt, acquisition and
adoption, physical cleanup and mandatory audit obligations may
survive retirement. Retain or transfer them through the declared
handoff, not by erasing the last command reference and hoping
a callback reconstructs it. If recovery fails, preserve fail-closed
old-owner fencing and expose unresolved work. A recovery promise
across reload, tab loss, offline interval, deployment or failover
requires its own surviving mechanism and compatibility contract.
Do not claim in-memory machine suspension implements these
durability guarantees.

## 11. Implementation navigation and work discipline

All the following paths exist at the reviewed baseline. Navigate
definitions, callers and tests rather than assuming this map proves
that each later physical contract is complete.

| Area | Source path |
| --- | --- |
| Authoring and semantics | src/gesso/choreo/core.cljc, semantics.cljc |
| Identity, knowledge and value shapes | src/gesso/choreo/identity.cljc, knowledge.cljc, type.cljc, internal/ |
| Verification and projection | src/gesso/choreo/verify.cljc, project.cljc |
| Execution | src/gesso/choreo/machine.cljc |
| Structural and concrete evidence | src/gesso/choreo/proof.cljc, realization.cljc, correspondence.cljc |
| Artifacts and registry | src/gesso/choreo/artifact.clj, preflight.clj |
| Whole application integration | src/gesso/live/application_preflight.clj, application_preflight/ |
| Browser realization | src/gesso/live/browser/choreo.cljs, adapter.cljc, runtime.cljs, shell.cljs |
| Browser recovery and presentation | src/gesso/live/browser/recovery_checkpoint.cljs, optimistic.cljs, continuity.cljs |
| Command resolution | src/gesso/model/command_resolution.clj |

Tests under test/gesso/choreo/ include matching core, semantics,
verify, project, machine, knowledge, identity, type, proof,
realization, correspondence, refinement, artifact and preflight
suites plus reference approval, chat and checkout fixtures. Typed
nominal checks and portable JVM/Node parity are documented in
[typed-clojure-context.md](typed-clojure-context.md).

For a change, identify the owning semantic layer and precise
obligation. Preserve original operation, source and runtime
identities. Check a positive case and adversarial neighbors:
missing or optional facts, unknown values, wrong role, wrong
correlation, overlapping receive alternatives, event/message
confusion, stale basis, out-of-order or duplicate delivery,
wrong execution/target owner and incompatible plan. Use the
existing actual gates from bb.edn and relevant CI. Extend global
semantics, verifier, projector, machine and correspondence
coherently when a language change requires it; do not hide a
new semantic action in an opaque local effect. Report unrun
gates and physical applicability separately.

## 12. Normative and implementation provenance

M08 used Gessoplan r5.1
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893, particularly the opening
sections of 02.04, 02.09, 03.01, 03.07, 03.10, 03.15, 03.16,
03.22, 04.03, 05.01 and 06.09. For exact requirements consult
the full relevant normative units at the resolved current revision.
The guide does not replace those units or certify the entire plan.

Implementation grounding: Gesso application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94 (after v3776).
Reviewed namespace descriptions and public function inventory
for the portable core, semantics, identity, knowledge, type,
verify, project, machine, proof, realization and correspondence;
initial artifact/preflight definitions and reference approval
fixture; other paths checked by tree inventory. This is a
source-grounded navigation and architecture synthesis, not
a full audit of all function bodies or the browser/gateway
implementation. No tests, proof checkers, physical qualification
or new theorem discharge were executed. No implementation or
normative plan changes were made. Historical SHAs are review
provenance, never retrieval defaults.
