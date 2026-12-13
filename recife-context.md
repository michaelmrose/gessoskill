# Recife / TLC — finite exploration context

Recife is a Clojure interface to finite-state model checking with TLC.
In Gesso it is used for scoped source-derived model/transition
regressions and counterexample detection. It is not the application
authoring language and does not replace proof, admission or physical
correspondence. See [ansatz-context.md](ansatz-context.md) and
[typed-clojure-context.md](typed-clojure-context.md).

## 1. Version and test lanes

At Gesso application-assurance 2a24e3a55b72664dc7b6d289edb4f5706bf05b94,
deps.edn declares pfeodrippe/recife 0.22.0 via :formal.
Upstream: https://github.com/pfeodrippe/recife .
Read pinned implementation/documentation when changing a checker or
codec boundary; M07 did not inspect the upstream artifact.

bb test:formal runs focused Recife/TLC checks; the current bb.edn
also includes them in bb test:jvm and the ordinary full bb test gate.
Keep Recife's transitive p5 externs off cljs.main/Closure builds.
For focused manual invocations inspect the test runner and aliases
rather than guessing command-line forms or changing classpaths.
Source present in an archive is not evidence that TLC ran.

## 2. Use source-derived semantics

R5.1 09.07, 10.10 and 10.11 require the application developer to
author ordinary admitted Gesso rules rather than a separate handwritten
TLA+/Recife model. Framework maintainers may generate a finite subject
from the original source or write an intentionally independent test
oracle. The latter's relevance and translation must be established
before transferring its result to an original application.

The inspected tests use recife.core/defproc, recife.helpers/definvariant
and recife.core/run-model. A typical actual call pattern (from the
finite correspondence test) is:

```clojure
(let [result (recife/run-model initial-state components
                               {:no-deadlock true :workers 1})]
  (if (instance? clojure.lang.IDeref result) @result result))
```

Here recife is an alias for recife.core; initial-state and components
belong to the actual fixture. This is not a complete runnable example.
The no-deadlock option deliberately disables deadlock checking in these
fixtures; do not report a deadlock-freedom result from them.
Do not assume scheduler fairness or liveness from safety exploration.

## 3. Existing Gesso test subjects

| Test path under test/gesso/ | Checked model scope |
| --- | --- |
| model/recife_integration_test.clj | Prepared transaction machine: one document, two competing prepared updates, one attempt each, serial orderings |
| assurance/proof/recife_finite_correspondence_test.clj | Two-operation enum/Boolean guarded transition model, finite oracle and independent enumeration |
| assurance/proof/durable_command_retry_recife_test.clj | Pure bounded retry/command semantics, two attempts and selected loss/ack/reconciliation events |
| assurance/example/claim_bounded_recife_test.clj | Original Claim catalog, depth-two bounded path replay with eight operation choices |

These are inspected source descriptions, not newly observed pass results.

The prepared-transaction test builds the subject from the original
prepared plans and delegates enabled actions through gesso.model.formal-transition
to tx-model/step. A mutant corrupts a result after the real transition
to test independent invariants. It does not realize physical XTDB
or establish authorization or unbounded refinement.

The finite correspondence test uses an independent finite-model oracle,
a separate local interpreter/enumeration and a restricted adapter of
source-derived guarded transitions. It checks independent TLC invariants
on observed states/traces, and requires both a source mutant and a
post-transition mutant to produce scoped counterexamples. This
correspondence is bounded to that model and does not certify the general
oracle or production implementation.

The durable-command retry test applies the real pure semantic step
function. It explicitly bounds attempts, resolution/loss and acknowledgement/
reconciliation. Its fixtures cover equal bindings, incompatible reuse
of one command ID and independent IDs. It encodes only two known string
IDs into tokens for the pinned codec, refusing unexpected strings.
That encoding is a fixture restriction, not permission to collapse
arbitrary command identities. Inadmissible events stutter; a duplicate
incorporation mutant must be detected. No physical retry authority,
XTDB atomicity, fairness or liveness follows.

The Claim test puts integer operation indices into TLC state and
replays them to the exact original typed states and operation/guard
coordinates. The scheduler inventory is checked against eight original
operations. It expects original safe exploration and a mutant trace
violating the ownership-and-journal invariant, then checks replay
and rejects transfer of the mutant trace to the original subject.
Depth two is a trace bound, not proof of all Claim histories.

## 4. Exact finite vs sampled vs incomplete

An exact finite result names a closed finite model, not all values of
an unbounded application type. For each subject record:

- Original source identity and independently required operation/property
  inventory, state/input domains and initial relation, including
  inhabitation and meaningful enabledness.
- Transition relation, nondeterminism, environmental steps, guard and
  rejection/unknown behavior, stuttering/terminal/deadlock treatment.
- Nominal identity, presence versus nil and state/trace equality; sound
  abstraction/quotient where used.
- Exact property, quantifiers, bounds and fairness assumptions if any.
- Checker version, options, actual exploration result, resource limits,
  completion/coverage and counterexample trace.
- Open original-source translation and production correspondence
  obligations.

A completed exhaustive exploration of an explicit finite graph
establishes the checked property for that graph. A completed bounded
prefix or representative-value model establishes only that smaller
claim. A state/depth/time/memory cutoff in a promised exhaustive
exploration is incomplete. Unsupported encoding, missing choice,
unexpected exception or unavailable checker is not success.
Counterexamples can remain genuine scoped failures even when a larger
run is incomplete; report actual trace and replay.

Enums/Booleans may admit complete finite domains. Integer, identity,
time and collection samples generally do not. Even every combination
of selected samples is not the entire infinite type. A vacuous invariant
can hold when no initial state exists or no operation can progress.
Check initialization and relevant positive behavior separately.

Safety, deadlock freedom, termination, fairness and leads-to are
different judgments. Do not infer that an invalidation eventually
arrives, a retry reconciles or a user sees a DOM update from a model
checking only reachable-state invariants.

## 5. Counterexample and abstraction discipline

Retain the original operation and input identity through state encoding
and replay. An abstract mutation must test a real property, not simply
inject a false status report. A deliberately failing negative control
must fail for its intended invariant/reason, not an unrelated codec or
tool failure. Keep independent observations where possible; checking
a copy of the same faulty algorithm is weaker than a separate oracle.

For transfer beyond the finite model, establish the appropriate checked
abstraction/refinement of original semantic transitions and a separate
production correspondence for the actual executor. State equality that
forgets causal history, attempted commands or owner generation may
invalidate a trace property. Do not drop those dimensions or omit
competing writers to obtain a smaller successful state space unless the
abstraction and claim explicitly justify it.

When an observed counterexample is relevant to Gesso, use the exact
source/trace to localize the defect, preserve it as a regression and
inspect the actual runtime boundary before claiming a real application
failure. Recheck the original subject after correction; do not merely
remove the failing operation or weaken its property.

## 6. Provenance and limits

M07 inspected the above four test files, selected actual Recife calls,
dependency declarations and formal gate configuration at Gesso
2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Normative sections 09.07,
10.11 and 10.12 were consulted at Gessoplan
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. This is scoped source guidance;
no TLC state counts, fresh counterexamples, run completion, upstream
checker implementation or physical correspondence were verified by
executing these tests in M07.
