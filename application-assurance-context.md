# Gesso application assurance and proof correspondence

Gesso's objective is to let application authors express business meaning
and declarative construction while the framework establishes the strongest
supported, applicable assurance of the assembled application. The application
author does not maintain a second handwritten formal application. The
framework derives obligations from the actual admitted source, checks them
with the relevant mechanism, and preserves the conditions under which the
results may be consumed.

Read [SKILL.md](SKILL.md) for source authority, [choreo-context.md](choreo-context.md)
for global and projected semantics, [biff-context.md](biff-context.md) and
[xtdb-context.md](xtdb-context.md) for model execution, and
[ansatz-context.md](ansatz-context.md), [typed-clojure-context.md](typed-clojure-context.md)
and [recife-context.md](recife-context.md) for the separate checking mechanisms.

This is an architectural and source-navigation guide, not a certificate,
new API specification, or claim that the intended R5.1 system is complete.
The normative source is Gessoplan r5.1; actual implementation facts come
from the verified Gesso checkout. The historical review subjects appear
at the end of this document.

## 1. What an assurance claim means

A claim is a precise proposition about a named subject, under named
premises, in a specified scope. It is not a generic assertion that an
application is safe. A proof establishes a proposition; an admission
policy determines whether the available evidence is sufficient for a
particular requested use.

Distinguish:

| Subject | Typical judgment |
| --- | --- |
| Original declaration | This is the actual supported source and its meaning |
| Typed rule | These declared readers and operations establish a valid Boolean expression |
| Abstract operation | This guard, assignment and frame define the admitted transition |
| Conditional proof | Under these premises, the specified conclusion follows |
| Finite model | This exact model satisfies the stated property within the established exploration scope |
| Source closure | The required declarations, judgments and dependencies are accounted for |
| Realization | The chosen implementation corresponds to the checked semantics |
| Physical installation | The current serving host actually uses the required realization |
| Occurrence | The observed effect belongs to this invocation, command and subject |
| Release or completion | The independently required obligations for this specific profile and milestone are satisfied |

These judgments have different evidence, owners and lifetimes. A theorem
does not become false merely because a later deployment no longer
satisfies its premises. Its production applicability can nevertheless
expire. Conversely a successful application run does not prove every
abstract theorem.

Distinguish structural correctness, correctness of the authored business
policy, and actual useful product behavior. A reject-all application may
preserve a safety invariant and have a closed registry while failing
HumanHelp's independently specified acceptance requirements. The framework
cannot infer the correct organization policy solely from a well-typed rule.

R5.1 Parts I, VII and IX–XII own these distinctions. The rest of this
guide identifies the appropriate first enforcing boundary instead of
asking every checker to establish every property.

## 2. Original source, supported rule language and opaque boundaries

The current gesso.assurance.rule/check-rule! validates closed data-only
rule declarations with exactly :readers and :expression. For example,
the namespace's actual syntax includes:

```clojure
{:readers #{:request/status :result/score}
 :expression [:and
              [:in [:read :request/status]
               [:literal #{:new :active :done}]]
              [:> [:read :result/score] [:literal 7]]]}
```

This is syntax, not a complete typed application declaration. The
supported rule AST contains literal scalar/finite-set values, declared
reads, presence tests, Boolean connectives, comparisons, membership and
implication. The syntax checker rejects unused or undeclared readers,
unknown operators, executable payloads and resource-limit violations.
It does not type-check, evaluate, prove, or install enforcement. Its
mathematical integer syntax is not a theorem about JVM/CLJS overflow.

Navigate src/gesso/assurance/rule.clj, rule_normalize.clj, rule_type.clj,
rule_eval.clj and rule_use_sites.clj. Inspect exact reader environments,
presence/nullable semantics, branch refinements, operator interpretation
and source-use bindings. Do not confuse present nil, absent, and present
false. External EDN should be parsed with a non-evaluating reader;
never eval an untrusted proof declaration.

The closed rule language is not a ban on ordinary Clojure. Arbitrary
computations and external services remain possible under explicit
contracts. The actual gesso.assurance.opaque namespace describes
unadmitted input/output rule contracts, implementation boundaries,
effect assertions and termination modes; validate-input! and
validate-result! check supplied binding maps. It does not execute the
opaque function. Output validation does not establish its source,
correctness, effect confinement, installed invocation or atomic guard.
An asserted pure function is not proven pure; a requested timeout does
not guarantee that execution can be interrupted. Preserve the exact
open premises or refuse the stronger profile.

A supported constructor derives original sources, operation interfaces
and required obligations. It must not accept a convenient caller-supplied
success report as a replacement for the source actually being constructed.
A standalone abstract checker can legitimately take a caller-selected
model; the result is about that model, not the installed application.

## 3. Obligation derivation and induction

For an invariant I and the admitted transition relation T, the basic
source-relative induction obligations are:

```text
Base: forall s. Initial(s) => I(s)

Step: forall s,x,s'.
      ALL-I(s) and T(s,x,s') => I(s')
```

ALL-I is the conjunction of every invariant in the declared catalog.
These obligations are derived for every invariant and, for preservation,
every operation in the selected original catalog. The proof must preserve
the exact pre/input/post types, guard, simultaneous assignments and frame.
An invariant mentioning no written field is not discharged just by
syntactic inspection: the claimed frame needs justification.

The actual src/gesso/assurance/proof/obligation.clj/derive-obligations!
constructs UNEVALUATED obligations for one guarded replacement. It
normalizes and checks the original construction and typed rules afresh;
it does not solve them or issue a certificate. Initial describes a
predicate, not the actual initialized database. Existence of a permitted
initial state and coverage of installed initial states are separate.

src/gesso/assurance/proof/induction.clj/check-induction! requires one
nonempty closed DECLARED operation set, every base case and every
operation/invariant preservation case. A missing or unsupported case
leaves the corresponding argument open. Its completed candidate is a
conditional abstract induction argument; it does not independently
establish rule soundness, real initializer coverage, completeness of
the physical writer universe or concrete implementation refinement.

Related source navigation: proof/operation_set.clj, proof/initial.clj,
proof/unified_preservation.clj, proof/induction_ledger.clj,
proof/induction_dependency.clj, proof/application_dependency.clj.
Check actual constructor inputs and normalized source identity rather
than assuming the illustrative mathematical notation is a public API.

The obligation denominator must come from the original selected source
and the independently required application capabilities, not the
subset of proof terms or executors that happened to be produced.
Removing an inconvenient operation from a self-consistent proof graph
does not prove preservation for the original catalog. A deliberately
smaller abstract subject is legitimate only if its scope is explicit.
Declared catalog completeness, physical writer completeness and
independent product completeness remain different questions.

## 4. Checking, custody, composition and consumption

R5.1 09.09 gives a logical pipeline, not a required number of compiler
passes:

1. Admit the original source and its scope.
2. Normalize preserving semantic identity and meaningful distinctions.
3. Elaborate names, types, projections and candidate derivations.
4. Independently derive the required obligation inventory.
5. Check evidence with the named kernel or specialized checker.
6. Check the proof graph and required original-source dependencies.
7. Account for used, discharged and still-open premises.
8. Issue the exact artifact category earned for one coherent generation.
9. Recheck applicability at the consumer's current boundary.

A coherent generation cannot combine stale proof source, a different
installed handler and unrelated browser bytes. Caches may reuse a
verified immutable result only under the correct applicability contract.

### Actual in-process admission mechanisms

src/gesso/assurance/admission.clj supplies JVM-local structural handles
for :subject-identity and :premise-structural-match. Admission requires
both the actual object and a private identity-keyed live registry entry
issued after the corresponding check. A caller-made instance, copied
map, fingerprint, serialized description or asserted :valid? does not
create an admitted handle. These structural handles are not proofs and
do not discharge a business premise.

src/gesso/assurance/proof/certificate.clj adds a separate opaque
CertificateHandle for three restricted proof categories:

| Proof kind | Original checker |
| --- | --- |
| :propositional | kernel/check-derivation! |
| :guarded-transition | derivation/check-transition-derivation! |
| :conditional-induction | induction/check-induction! |

admit-certificate! takes original proof source and a live dependency
graph handle plus current graph declaration and exact expected open
premises/obligations. The graph root must be the exact proof subject;
declared dependencies must be reachable and match current identity.
require-current-certificate! is the consumption boundary, not merely
a test for a record's shape. Inspect actual arguments and issuance/
recheck behavior before invoking these APIs.

These certificates are scoped, JVM-local handles, not signed portable
proof documents, transaction permission or all-application certification.
The code explicitly retains independent checker soundness and physical
correspondence as separate obligations. There is no supported general
caller-provided checker success callback that turns data into proof
authority at the structural admission boundary.

The trusted-JVM threat model matters: these private registries defend
against forged/copyable data and accidental API misuse under trusted
code. Reflection, arbitrary Var replacement, compiled-code alteration
or other equivalent JVM privileges are not excluded adversaries by
these mechanisms. Do not claim cryptographic attestation, sandboxing
or durable cross-process custody from object identity.

### Dependencies and composition

R5.1 09.10 requires both well-formed dependency structure and independently
required source closure. Each exported guarantee has the exact producer,
proposition, semantic subject, implementation dependencies where relevant
and premise footprint. Matching a friendly name, expected kind or digest
does not establish semantic compatibility; changed contracts require a
direction-sensitive checked compatibility argument.

The current proof/application_dependency.clj extends the induction graph
with source-recomputed ledger, operation evidence, invariant cases and
open meta-premises. Its sole root depends on the original argument and
ledger. ApplicationDependencyHandle remains a source/structural closure
handle for the DECLARED abstract catalog, not physical completeness,
proof authority or admission of an installed application. Rechecking
requires fresh source and graph.

The proof/application_assurance_report.clj summary recomputes the
declared closure, operation-interface composition, provenance and observed
writer accounting from their original inputs. It expressly leaves
independent kernel soundness, complete installed adoption, physical
writer coverage, universal transition refinement, browser correspondence
and certification/admission unestablished in that report category.
Do not alter those flags to represent a separate stronger result. Use
the appropriate actual later checker/issuer for a different claim.

A runtime realization graph may contain feedback (e.g. Live and Refresh).
The evidence justification must be well founded: a report cannot
establish the authenticity of its own producer merely by describing it.

## 5. Premises, trust and failure dispositions

R5.1 09.11 defines assumptions as scoped propositions, not generic
strings or switches. They bind the applicable original source,
nominal subject, variables/types, producer, authority, temporal/basis,
implementation and allowed use. Do not unify two premises based on
similar names or equal values if the actual subjects or scopes differ.

Distinguish used premises, unused declarations, independently discharged
premises, conditionally accepted premises and unsupported/contradicted
requirements. A downstream guarantee inherits the premises needed for
that guarantee, not an arbitrary union of all assumptions in the
namespace. A successful structural match does not make a premise true.

A profile can explicitly permit a particular open provider or opaque
premise. It cannot quietly reinterpret an unavailable mandatory check
as an accepted premise. A stronger requested profile must fail at its
enforcing boundary or the maintainer must explicitly select a separately
identified weaker claim.

For backend example, reference_xtdb_provider_contract.clj specifies
open requirements for a selected fragment; reference_xtdb_artifact_origin.clj
observes selected class/resource origins and reviewed JAR bytes;
reference_xtdb_provider_trust.clj prepares/declares an exact open
provider scope. The latter's base result explicitly does not establish
provider correspondence, loaded-provider identity, writer coverage,
universal refinement, premise acceptance or proof discharge. This
is scoped trust infrastructure, not an implementation theorem.
See xtdb-context.md for details.

Report malformed, unsupported, incomplete, unavailable, contradicted,
stale and not-run cases honestly. Do not turn timeout into a counterexample
or absence of counterexamples into proof. Preserve actual observed
failure causes and the first affected obligation. A weaker compatibility
path cannot inherit a managed path's credentials or effect rights.

## 6. Whole-application construction and preflight

R5.1 Part VII requires a typed closure graph joining semantic sources,
checked evidence, selected realizations and physical bindings.
The original application definition and independent capability/policy
inventory determine required nodes and edges. A supplied list of
available handlers cannot determine its own required denominator.

The ordinary implementation entry points are under src/gesso/live/:

- application_authoring.clj: source-owned optimistic application and
  Live reader composition. prepare-backbone! requires an original
  operation set agreeing with options, routes and required plan keys;
  require-source-application! is a source-construction seam.
- application_preflight.clj: check-application-assembly,
  require-application-assembly!, check-rendered-surface,
  require-rendered-surface!, checked-rendered-response!,
  wrap-application-handler and start-biff-application!.
- application_preflight/: specialized closure, surface, route,
  authoritative, operation-family, relational and formal checks.

The current ApplicationAssembly combines already-closed browser,
operation, route, trusted execution, settlement/progression, Live
publication, invalidation and authoritative acquisition relations
with exact generated browser artifacts. Optional rendered-surface
snapshots validate actual affordance-to-operation/plan/route joins.
Dynamic Clojure rendering is checked at canonical pre-serialization
boundaries, not by pretending every possible Hiccup value is enumerable.
Canonical Gesso/Biff startup installs the checked handler module and
requires its start-order placement.

Important limits from the actual namespace: ApplicationAssembly alone
does not prove the installed server uses that startup, that later
arbitrary code does not replace :biff.ring/handler, that a server module
consumes that key, or that hand-serialized HTML is impossible. The
assurance explanation module describes current checked reports; it
does not issue certificates or establish arbitrary render completeness.

The certified_contract.clj submodule adds an issued Ring handler bound
to an exact issued certified-plan executor and fresh assembly-owned
source. check-certified-contracts! checks the declared route IDs
against an actual route-handler table. That table must be obtained
from the active installation, not a second claimed registry. The
module does not itself install routes or detect arbitrary later handler
replacement from a stale snapshot. Authorization, model atomicity,
rendering and XTDB refinement remain distinct premises/obligations.

Avoid bypassing canonical metadata: a protected semantic route must
not silently degrade into an unmarked physical HTTP request because
its :choreo/op binding is missing. Missing static construction
requirements must fail early; dynamic authorization and transaction
guards are checked at their actual effect boundary.

## 7. The production correspondence ladder

R5.1 09.12 and 10.09 require explicit directional relations between
original semantics, implementation and actual physical effects.

| Edge | What needs to be established |
| --- | --- |
| Original source -> normalized checked semantics | Actual source identities, operators, typed readers, declarations, coverage and semantic preservation |
| Checked semantics -> issued realization | Exact operation, plan, callable, required inputs, effect and response contract |
| Issued realization -> installed host | Actual route/handler, worker, initializer, provider, assets and generation |
| Installed host -> physical occurrence | Actual authenticated invocation, command binding, protected effect, provider and correlated observation |
| Physical occurrence -> abstract transition | Representation/temporal relation, protected prestate and input, actual outcome, full write and frame interpretation |
| Browser plan -> loaded runtime | Exact emitted artifact, served bytes, selected plan, loaded dependencies, current host contract |
| Physical browser effect -> adopted view | Scoped authority/observation, current target, owner, event identity and actual completion |

Each relation names its source/target, permitted hidden steps,
observation alphabet, direction, assumptions and failure cases.
Reverse traceability from formal obligation to the actual enforcing
production seam does NOT assert reverse simulation or that every
formal trace is realizable in production.

Physical correctness is not just an assertion that the function with
the right name was called. The production path may use a different
executor, prepare different operations, read a stale basis or invoke
a callback under the wrong owner. Formal proof premises need to
return to the boundary that can actually enforce or observe them.

In particular:

- A read before a transaction is not necessarily its actual protected
  predecessor. Account for all current guard dependencies, physical
  effects, transaction ordering, valid/system time, representation,
  conflict and frame conditions.
- Definitive submission-attempt failure need not close a command.
  A compatible retained record can prove historical incorporation
  without attributing the winning invocation. See the outcome
  contract in choreo-context.md and backend details in xtdb-context.md.
- Enqueue, network receipt, HTTP success, durable commit and browser
  adoption are separate events. A later report cannot retroactively
  veto an already-executed effect.
- A passing in-process Ring test does not establish a network-facing
  Aleph/proxy path, a served browser asset or real DOM convergence.
- A failed provider/installation premise cannot be repaired by
  strengthening a proof-shaped map.

A useful production-obligation record names the source requirement,
formal subject and exact proposition, actual boundary/callable/host,
concrete representation, first enforcing mechanism, positive and
negative controls, evidence origin and limits, residual premises and
change-triggered invalidation. R5.1 10.09 and 10.12 define the detailed
record responsibilities; this is not a new prescribed map API.

## 8. Writer coverage and installed history

The writer universe is not the set of public HTTP routes. Initializers,
background jobs, maintenance/administrative paths, outbox workers,
other processes and external provider clients can affect the same
protected facts. The required coverage scope and any exclusion need
independent support. If an effect cannot be mediated or observed
as required by the profile, do not silently omit it.

The current proof/application_writer_coverage.clj joins the declared
application closure with the independent-operation/issued-executor/
host-observed entry-point check. It rederives the inventories and
reports missing/unmodeled/unclassified entries. Even exact ID
agreement is not evidence of enumerator exhaustiveness, semantic
equivalence, actual XTDB refinement or absence of bypass writers.

Navigate proof/physical_writer_inventory.clj,
proof/physical_writer_capability_coverage.clj,
proof/transaction_submission_correspondence.clj,
proof/installed_route_guarded_correspondence.clj,
reference_installed_writer_classification.clj,
reference_installed_writer_history.clj, reference_writer_isolation.clj,
reference_transition_refinement.clj and provider_refinement.clj.
These paths are locators for the actual selected checking contracts,
not a statement that every writer is mediated or every checker
universally sound.

The reference_* family develops narrow evidence for actual mapped
Claim operations, source/log envelopes, temporal and recovery
relationships. Do not transfer a result for one restricted fragment
to arbitrary XTDB operations or other providers. Inspect exact
supported operation, history range, retained-log coverage, source
envelope and trusted premise.

operational_report.clj describes the host-owned history controller's
last persisted observation. It does not query the current database
or authenticate a caller-supplied snapshot. Its checked frontier is
relative to a sampled target; the current frontier is explicitly
not observed, and history beyond it and complete application
refinement remain open. Transaction-ID distance is not a count of
pending transactions.

## 9. Operational qualification and evidence custody

The current implementation has a substantial selected Operational
qualification family beyond the earlier generic diagnostic preflights.
Use the actual selected profile and issuer, not a generalized claim
based on their names.

Starting points under src/gesso/assurance/:

| Source | Navigation |
| --- | --- |
| operational_review.clj | Independently reviewed Profile O requirement floor |
| operational_release_requirements.clj | Original release floor and submitted-evidence precheck |
| operational_*_inventory.clj | Selected semantic, application, installation, writer, browser, recovery and replay inventories |
| operational_release_build.clj, operational_release_applicability.clj | Build/issuer applicability observations |
| example/claim_profile.clj, example/claim_profile_jobs.clj | Selected profile and job definitions |
| example/claim_profile_run.clj | Run/checkout binding, managed jobs, collection and correlation |
| example/claim_release_admission.clj | Operational candidate-to-private-installation issuer and later decisions |
| example/claim_boot.clj, example/reservation_assembly.clj | Actual proving application construction/installation navigation |

The independent Operational review floor is not an exhaustive census.
Do not derive it from the routes being reviewed. The release requirements
module describes original duties and selected consumer locators;
matching a submission is a precheck, not qualification. The applicability
observer inspects selected resource origins and current conditional
evidence; its own description explicitly excludes loaded-bytecode
attestation.

claim_profile_run correlates selected run subjects with Shard subprocess
results, bindings, environment and collected observations. Its execution
evidence is descriptive, not by itself a qualified control or admission
token. Inspect the current managed attempt, collection and custody
contracts and the actual bb.edn/CLI entry before running it. Do not
manufacture job markers, fixtures, observation files, a checkout or
runtime identity to satisfy a real qualification. A successful job
summary is not independent proof of evidence custody.

claim_release_admission is a dedicated trusted-JVM issuer for a
selected Operational candidate-to-private-installation decision.
Its source explicitly states production qualification is incomplete
and disallows caller-supplied verifier/report/fixture credentials as
a way to open that boundary. The namespace exposes admit-operational!,
install-admitted!, activate-admitted!, completion and review/closure
operations. These names do not establish that a particular run has
earned a credential or that a profile is complete. Read the exact
current prerequisites and state transitions. Report actually observed
runs and residual blockers, never infer success from the presence
of issuance functions.

Keep proof source, exact generated artifacts, actual toolchain/run
identity, logs, failure evidence, collected custody, review/issuer
identity and current subject applicability distinct. Hashes protect
identity/integrity within the relevant trust contract; they do not
authenticate what an untrusted observer claims happened. Source
snapshot retrieval is not native qualification with a clean Git
checkout, nor is running a narrow test a substitute for required
real browser/provider or managed collection evidence.

See [testing-context.md](testing-context.md) for detailed Ygg/Shard,
qualification execution and evidence-custody guidance; read current bb.edn.

## 10. Release decisions and independent completion scopes

R5.1 Part XI specifies four decisions with different current subjects:

| Decision | Required scope |
| --- | --- |
| Candidate admission | Exact semantic/build candidate and original requirement/profile ledger |
| Installation eligibility | Actual private host, handlers, workers, providers, credentials, assets and enforcing gates |
| Activation eligibility | Current generation, traffic exposure, overlap, compatibility, retirement and recovery conditions |
| Completion claim | Every independently required product capability and evidence gate for the named milestone |

These are logical distinctions, not a mandated four-call API. A
candidate is not installation, installation is not public traffic
activation, and activation is not success of all product journeys.

The current release/decision.clj provides assess! and freeze-intent!.
It fixes the requested original requirement denominator and four
decision subjects, checks the supplied original inventory and gate
results and refuses missing/malformed gates, downgraded profiles,
missing required negative controls or subject changes. Its callback
origins are trusted inputs. The report is a selected diagnostic, not
release permission, certificate, activation capability or issuer.
A historical green report must be re-evaluated for current scope.

release/traffic_fence.clj is a host-local enforcing Ring mechanism.
It binds one handler/guard generation, holds read leases for synchronous
requests and exclusive transitions for activation/retirement. Stale
candidates cannot replace newer generations. Delayed/streaming bodies
require a separately admitted continuation path, including the exact
current SSE response and retained continuation; the permit is not
delivery or termination evidence. The supplied qualify! callback
is a trusted premise here. The issued entrypoint must actually be
installed as the protected path; this mechanism cannot discover
bypass workers/routes or issue a release decision on its own.
See actual fenced_biff_http.clj, aleph_sse_lease.clj and
aleph_write_lease.clj for the selected implementation seams.

Required gate statuses include :passed, :failed, :incomplete,
:unavailable, :unsupported, :skipped, :stale, :missing. The aggregate
status is explanatory only after the required set and actual evidence
have been validated. Do not remove an unavailable gate, lower the
profile or silently reduce the requirement denominator to reach green.

Report the four R5.1 completion scopes independently: Operational
application completion, compositional certification, external formal
verification, and multi-node production completion. One successful
selected run or formal theorem does not complete the others.
The accepted design is an intended end state, not an implementation
completion certificate.

## 11. How to strengthen an assurance boundary

Begin with a precise original-source obligation and its first enforcing
boundary. Identify the selected profile, exact subject and existing
checker/issuer, and whether the problem is missing semantic coverage,
logical validity, source identity, installation, physical realization,
evidence custody or product behavior.

Use the actual production path and original sources. Add positive
coverage and nearby deliberate violations appropriate to the claim:
missing operation/invariant, stale or substituted proof, wrong subject
or nominal category, incomplete dependency graph, missing physical
writer, incorrect guard/frame, route bypass, replaced callable, provider
mismatch, misattributed command outcome, stale runtime/target or
missing required recovery. Choose controls that fail for the intended
reason, not a malformed setup. When checking physical execution, use
real relevant layers and identify fixtures or substitutions explicitly.

Never strengthen an assertion by weakening the original check, converting
mandatory evidence to a caller-supplied premise, or copying negative
flags into a new success report. A useful increment closes one named
obligation with applicable evidence or makes the exact residual gap
visible. Preserve the distinct issued artifact categories and runtime
authority boundaries. Report scope, actual tests/results, unrun gates,
and next unresolved obligations, not an invented percentage of proof
completion.

## 12. Review provenance and limits

M09 consulted Gessoplan r5.1
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893, specifically the opening
sections of 07.03, 07.04, 07.11, 09.09–09.12, 10.09, 11.02 and 11.06.
Use the full relevant normative units for implementation changes.

Implementation grounding: Gesso application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Inspected namespace
descriptions and selected public definition inventories for rule,
opaque, admission, obligation, induction, certificate, application
dependency/report/writer coverage, application authoring/preflight,
certified contracts, provider trust, operational report/review/release
requirements/applicability, Claim profile run and release admission,
release decision and traffic fence. Other listed paths are navigation
from the repository tree, not a full audit of their implementations.
This revision is a source-grounded synthesis. It does not execute
proofs or tests, audit every issuer body, establish a particular
Operational run's success, certify a provider, or discharge any new
physical or formal obligation. No Gesso implementation, dependencies
or normative design were changed. Resolve current repository identities
for subsequent work; these SHAs are historical review provenance.
