# Ansatz and official Lean — Gesso proof context

Ansatz is an optional theorem-proving dependency, not Gesso's application
language. Application authors express ordinary Clojure business rules and
managed constructions; Gesso derives the supported obligations. Read
[SKILL.md](SKILL.md) for evidence authority, [typed-clojure-context.md](typed-clojure-context.md)
for static typing, and [recife-context.md](recife-context.md) for finite exploration.

## 1. Version and source discipline

At Gesso application-assurance 2a24e3a55b72664dc7b6d289edb4f5706bf05b94,
deps.edn pins org.replikativ/ansatz 0.2.617 in the opt-in :ansatz alias.
Typed Clojure 1.4.0 and Recife 0.22.0 occupy separate aliases. Official
Lean qualification pins Lean 4.19.0 independently in its workflow.

Upstream: https://github.com/replikativ/ansatz . A previously supplied
Ansatz source archive identified commit
65dd840514740efada21d6a8376c7f686d3d70fe (0.2.634, 2026-11-13).
It is newer than the Gesso pin; do not substitute it, assume its API
or treat that archive as proof of the loaded 0.2.617 artifact identity.
The exact pinned upstream implementation was not independently inspected
in M07. The current Gesso pilot source is the basis for the API usage
described here; inspect the pinned artifact when changing that boundary.

Keep optional proof dependencies off normal application/CLJS classpaths.
Use the exact current dependency configuration and CI recipe. Do not
silently change a proof's environment or assume an older qualification
applies to a changed dependency.

## 2. Separate proof mechanisms and subjects

Ansatz implements Lean-style dependent type theory on the JVM with
Clojure surface elaboration, tactics, theorem environments and a Java
checking kernel. Elaborators and tactics construct candidate proof terms;
a kernel checks the precise proposition in its environment. Successful
tactic execution is not by itself a checked theorem, and a checked
theorem does not automatically establish its applicability to a source
program. The newer reference snapshot has additional surface features,
which need exact-version verification before use.

Distinguish:

| Mechanism | Subject and limit |
| --- | --- |
| Gesso executable semantic core | Defines supported rule/transition meaning; not thereby a proof of its own soundness |
| Gesso propositional kernel | Checks source derivations in its closed admitted fragment; report is not an admission capability |
| Ansatz | Independently implemented dependent-type kernel checks particular generated propositions/proofs under its environment |
| Official Lean 4 | Separate executable checker for formal theorem subjects; not invoked by simply running Ansatz |
| Typed Clojure | Static source/type checks, not a universal semantic or physical proof |
| Recife/TLC | Finite state/trace exploration; scope and completeness must be named |

The external theorem checker, original-source translation, proof issuer,
runtime capability and physical realization are separate trust boundaries.
Gesso's normative R5.1 sections 09.05 and 10.10 require source-derived
judgments and a concrete external metatheorem target; section 10.12
requires reproducible exact-subject evidence.

## 3. Gesso's closed propositional kernel

src/gesso/assurance/proof/kernel.clj defines kernel version 1,
check-derivation!, and a copyable unadmitted checked-derivation report.
Input consists of exact subject, nominal variable context, named premises,
ordered steps and goal, not a stored checking report. Propositions are
independently re-parsed and typed. References must precede their use;
all declared premises and steps participate in the final derivation.
The used premises remain open.

The seven admitted inference rules are:

- :premise
- :truth-introduction
- :implication-reflexivity
- :conjunction-introduction
- :conjunction-elimination
- :implication-elimination
- :disjunction-introduction

Preserve arities, operand ordering, exact indexed children and source
identities. Kernel v1 does not provide atomic-truth axioms, arithmetic
solving, classical excluded middle, arbitrary rewriting or hypothetical
context discharge. A connective in formula syntax does not license an
additional inference rule. Its resource limits and source parsing are
part of the executable acceptance boundary. Do not bypass rechecking
with copied reports or assert meta-soundness from the checker itself.

## 4. Existing Ansatz pilots and their exact obligations

At the M07 baseline there are 16 ansatz_*_pilot.clj files under
test/gesso/assurance/. The central ansatz_reservation_pilot.clj derives
conditional preservation propositions for the three original reservation
invariants across the original declared operation catalog, using signed
integer claim bounds and a closed status enumeration. It also checks
the initial-condition predicate's implication of invariants and a
nonvacuity witness. That is not evidence of the installed initial state.

The actual pinned API pattern in the pilot is:

```clojure
(require '[ansatz.core :as ansatz]
         '[ansatz.kernel.env :as kernel])
;; Within the pilot's prepared theorem environment:
(let [[goal proof] (binding [ansatz/*verbose* false]
                     (ansatz/prove-law parameters goal-form proof-script))
      env (ansatz/env)
      expected (:type-ansatz
                 (ansatz/elab-signature env
                   (ansatz/parse-params parameters) goal-form))]
  (and (= expected goal)
       (kernel/verifies? env goal proof)))
```

This is an excerpted API pattern, not a runnable standalone test or a
complete proof-admission procedure. parameters, goal-form and proof-script
must be generated from the actual obligation. CI explicitly loads Init.
The real pilot additionally checks the dependency closure, source shape,
exact subjects and live proof-handle consumption.

The pilot's independent re-elaboration of the expected proposition uses
the same public elaborator as prove-law: it checks kernel-expression
identity, not independent translator soundness. It rejects a valid
proof of an unrelated goal. It also checks literal replacement premises
against actual source normalization and compares independent abstract
observers on bounded witnesses. Those comparisons do not establish
universal source-to-Ansatz or physical correspondence.

The explicit dependency policy
:ansatz-reservation-pilot/lean-core-axioms-v1 permits only propext,
Quot.sound and Classical.choice. The experimental closure traversal
starts from both goal and proof, walks declaration types, definition/
theorem/opaque bodies, recursor right-hand sides and relevant inductive
metadata. Reject unresolved and non-safe dependencies and unpermitted
axioms (including sorryAx). This is an explicit assumption/dependency
policy, not proof of those axioms or certification of Ansatz's kernel.

The pilot issues a nominal proof handle and a separate expected-subject
token and rechecks the current proposition and dependencies at consumption.
Type distinction and registry-backed subject identity matter; neither
handle is an application-admission or authority credential. Do not
convert successful pilot checking into a certificate.

Companion pilots exercise finite enums, rule and observation semantics,
initialization/induction, typed read/prestate gates, literal preservation,
mapped-prestate cardinality and transition bridges. Inspect each actual
pilot for its original source, admitted fragment, assumptions and
counterexamples. Do not generalize their combined success into proof
of arbitrary Clojure or all of HumanHelp.

## 5. The imported theorem environment

A kernel-accepted term depends on the declarations in its environment.
Check theorem-store identity, import mode, dependency closure and allowed
axioms. Successful import is not necessarily independent rechecking.

The historical 0.2.634 reference note recorded that load-init! defaults
to trusted replay and that :verify? true requests isolated rechecking;
load-export! defaults to verified replay in that newer snapshot.
These are not verified 0.2.617 API guarantees. Inspect the actual
pinned dependency before changing import/replay behavior. A Maven
bundle is not necessarily a complete Lean/Mathlib environment.

For upstream investigation, the historical source navigation is:

| Path in the newer reference checkout | Purpose |
| --- | --- |
| src/ansatz/core.clj | Surface/session setup, elaboration, theorem APIs |
| src/ansatz/kernel/env.clj | Environment and checking interface |
| src-java/ansatz/kernel/ | Kernel types, reduction, inductive checking |
| src/ansatz/surface/ | Elaboration, ingestion, surface language |
| src/ansatz/tactic/ | Candidate proof construction |
| src/ansatz/export/ | Replay, dependency inspection and export |
| doc/ and examples/ | Tool-specific theory, usage and examples |

Confirm these paths and behavior at the version actually used.

## 6. Official Lean S0/S1 qualification

formal/PropositionalV1.lean imports Init and defines independent
abstract syntax, Boolean valuation and interpretation. Atoms are
nominal and opaque. Ordered conjunction/disjunction tails preserve
duplicates and positions, with at least two operands. Formal tails
can be arbitrarily finite; executable resource/typing restrictions
are not thereby proved.

The qualification drivers in test/gesso/assurance/proof/ are
s0_qualification.clj, s1_qualification.clj and the shared generated
formal-formula-v1 fixture. The S0/S1 theorem subjects include:

```text
step_sound:
  ∀ Γ sources goal, Step Γ sources goal → Entails Γ sources goal

accepted_derivation_sound:
  ∀ Γ lines goal, AcceptedDerivation Γ lines goal → Entails Γ [] goal
```

These statements are about the formal relations and valuations,
not the production Clojure function. Open premises are not discharged
by conditional entailment; nonvacuity is separate. An abstract theorem
does not establish the truth of a Membership predicate or a transaction.

S0 audits the seven rule-soundness theorems and step_sound, and requires
specific missing-constructor mutant failures. S1 additionally checks
accepted_derivation_sound, exact theorem types, reviewed source and
generated fixture hashes, and negative controls for missing acceptance
and a weaker theorem. Both audit allowed axioms and invoke Lean with
warnings treated as errors. S1's driver explicitly describes itself
as diagnostic only, not admission evidence.

.github/workflows/lean-qualification.yml is the executable recipe.
At the inspected head it runs separate s0/s1 lanes on Java 25, pins
Lean 4.19.0 and the release archive SHA-256, checks exact Git HEAD and
tracked-tree cleanliness, verifies formal/generated subject, runs the
actual Lean process with negative controls, and retains logs, checker/
release digests and subject identity in
lean-<qualification>-<commit SHA>-<run attempt> artifacts even on failure.
Do not replace these checks with a mock Lean executable or loosen
expected theorem types/hashes to make a changed subject pass. A subject
change needs explicit review and applicable requalification.

An historical stage label is not a proposition identity. In particular
doc/gesso-assurance-s1-typed-semantics-checkpoint.org addresses a different
typed-rule semantic foundation and leaves its universal S1 correspondence
open. Do not conflate that S1 with the Lean abstract derivation theorem.

## 7. Remaining correspondence and reproducible evidence

R5.1 10.10 targets the closed inference system first, then the acceptance/
implementation correspondence. The abstract theorem must be related to
the actual Gesso parser, normalizer, typed proposition semantics and
checker acceptance. Neither exact fixtures nor finite differential and
mutation tests alone provide a universal transfer theorem. Later
source-to-operation, physical XTDB, browser and application-composition
bridges remain separate. Do not use old v2941–2960 roadmap allocations
as current status; inspect actual source, ledger and evidence.

For each result record exact original subject, generated proposition,
assumptions, formal/checker and toolchain identity, proof/dependency
closure, actual exit/result and remaining bridges. Revalidate current
applicability separately from mathematical validity.

Ansatz's CI recipe is .github/workflows/ansatz-assurance.yml. It uses
Java 21 and pinned Clojure CLI, dynamically discovers pilots, loads Init,
runs adjacent rule/transition regressions via clojure -M:typed:ansatz
with a generated script, and checks floors of 14 pilots and 193 tests
and zero failures/errors. The 16 files observed in the tree are not
a measured run count. Floors are regression controls, not independently
established proof coverage. Inspect current CI before running.
An individual pilot has a -main entry point; use the actual alias and
command contract, avoiding :test main-opts interference.

## 8. Provenance and limits

M07 inspected Gesso deps.edn, the reservation pilot and selected proof
code, formal/PropositionalV1.lean, S0/S1 drivers, historical typed
checkpoint and the three verification workflows at
2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Relevant R5.1 sections 09.05,
09.07 and 10.10–10.12 were inspected at
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. No actual Ansatz, Lean, Typed
Clojure or Recife execution or artifact qualification is claimed by
this documentation revision. Historical upstream navigation is retained
with version caveats; no pinned upstream dependency audit was performed.
