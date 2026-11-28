# Ansatz — Gesso dependency context

Purpose: compact seed and source navigation guide for Gesso's theorem-proving work. Ansatz is a verification dependency, not Gesso's application language. Downstream developers should continue to declare ordinary Clojure business rules and managed UI constructions; Gesso generates supported formal obligations.

## Identity and version discipline

- Upstream: https://github.com/replikativ/ansatz ; artifact: `org.replikativ/ansatz` (Clojars).
- Supplied `ansatz` gzip archive: snapshot commit `65dd840514740efada21d6a8376c7f686d3d70fe`, dated 2026-11-13, tag/description `0.2.634`, subject `Structural smart unfolding and eq_def; unfold takes locations (Lean parity) (#426)`.
- Gesso v2930 `deps.edn` pins **0.2.617** via opt-in `:ansatz` alias. The supplied snapshot has only one commit in its accessible history; the older release was not verified from that checkout. Do not silently replace the pinned dependency with 0.2.634 or assume later APIs or tactics exist in 0.2.617. The Gesso pilots demonstrate the intended pinned API; test against that version.
- Gesso also pins Typed Clojure 1.4.0 (`:typed`) and Recife 0.22.0 (`:formal`). These are distinct verification mechanisms. Keep optional proof dependencies out of ordinary application/CLJS builds. In particular Recife's transitive externs can conflict with Closure compilation.

## What Ansatz provides

Ansatz implements Lean-style dependent type theory (Calculus of Inductive Constructions) in the JVM, with Clojure surface syntax, elaboration, tactics, theorem environments and a Java checking kernel. It supports inductive types, structures, recursive functions with checked termination, theorem declarations, pattern matching and verified-function code generation. Malli schema integration and differential checks are available in the newer snapshot. These capabilities do not mean arbitrary existing Clojure functions are verified automatically.

A useful architectural separation: Clojure elaborators/tactics construct terms; the kernel checks the closed proof against its precise proposition. An assertion about a Gesso model is meaningful only if translation and dependency qualification connect that proposition to the actual original subject. Ansatz's kernel is an independent implementation relative to Gesso's kernel, not an execution of the official Lean 4 C++ kernel. Independently replaying a proof in Lean itself requires a compatible proof export/checking workflow and pinned Lean toolchain; do not claim that has happened merely because Ansatz accepted a term.

## Source navigation (relative to upstream repository)

| Path | What to inspect |
|---|---|
| `README.md`, `doc/tutorial.md`, `doc/lean4-for-clojurians.md` | Surface language, examples, usage |
| `src/ansatz/core.clj` | Session setup, `env`, `load-init!`, `load-export!`, `prove-law`, theorem/inductive/verified-function macros |
| `src/ansatz/kernel/env.clj` | Immutable environments, constants, `check-constant`, `verifies?`, dependency lookup |
| `src-java/ansatz/kernel/{TypeChecker,Expr,Env,Level,ConstantInfo,InductiveChecker}.java` | Kernel implementation, type inference, reduction/definitional equality, inductives |
| `src/ansatz/surface/{elaborate,ingest,api,match,schema}.clj` | Surface expression and type elaboration |
| `src/ansatz/tactic/` | Proof states, extraction, tactics (`simp`, `omega`, arithmetic, etc.) |
| `src/ansatz/export/{replay,parser,non_safe,evidence,writer}.clj` | Export ingestion, dependency analysis and replay |
| `doc/{kernel,kernel-validation,stores,store-evidence,bundle-semantic-policy}.md` | Kernel theory, import/store/evidence contracts |
| `examples/{verified_list,sorting,rbtree}.clj` | Inductive proofs and verified functions |

Full commit reference: https://github.com/replikativ/ansatz/tree/65dd840514740efada21d6a8376c7f686d3d70fe

## Existing Gesso integration (use this before designing new proof machinery)

Gesso's opt-in proof pilots live under `test/gesso/assurance/ansatz_*_pilot.clj` (not `_test.clj`, to avoid implicit dependency in normal test discovery). The central reusable path is `ansatz_reservation_pilot.clj`, with companion finite-enum, rule-semantics, observation-gate, mixed initialization/induction, typed-read and transition-correspondence pilots. These generate obligations from original Gesso catalogs rather than asking application developers to duplicate their rules.

The actual central pilot calls:

```clojure
(require '[ansatz.core :as ansatz]
         '[ansatz.kernel.env :as kernel])
(binding [ansatz/*verbose* false]
  (ansatz/load-init!))
;; parameters, goal-form, proof-script are derived for an actual obligation.
(let [[goal proof] (ansatz/prove-law parameters goal-form proof-script)
      env (ansatz/env)
      expected (:type-ansatz
                 (ansatz/elab-signature env
                   (ansatz/parse-params parameters) goal-form))]
  (and (= expected goal)
       (kernel/verifies? env goal proof)))
```

This illustrates the existing API pattern, not a standalone test or complete admission procedure. `prove-law` returns a goal/proof pair without installing a theorem. `verifies?` in the inspected newer source uses a checked throwaway theorem declaration, rejects nil goal/proof and returns false on exceptions. Do not replace it with type inference alone or merely trust successful tactic execution. The Gesso pilot re-elaborates its exact expected goal, checks proof validity, traverses dependencies from both goal and proof (including bodies and relevant inductive/recursor links), and rejects unqualified dependencies.

The existing Gesso policy `:ansatz-reservation-pilot/lean-core-axioms-v1` allows only `propext`, `Quot.sound`, `Classical.choice`; rejects unresolved and non-safe dependencies, `sorryAx` and arbitrary user axioms. This is an explicit foundational assumption policy, not a proof of those axioms. Preserve nominal source identities, types, proposition identities, generation and proof/dependency applicability. Never treat a copied proof-shaped map as authority.

Important newer-source detail: `load-init!` defaults to TRUST replay of the bundled Init tier; `:verify? true` requests isolated rechecking in 0.2.634. `load-export!` defaults to verified replay in that version. Confirm exact semantics and availability in 0.2.617 before using these options. A kernel-checked theorem under an imported environment remains conditional on the trusted/imported declarations and their qualification. A Maven bundle is not necessarily a full Lean/Mathlib store.

## Next roadmap: v2941–2960

Consult the current roadmap and actual Gesso head before working; the v2901–3000 plan allocates these slots to S0/S1 and bounded S2. Relevant Gesso source: `src/gesso/assurance/proof/kernel.clj`, the proof/certificate and application-assurance consumers, `doc/gesso-assurance-kernel-soundness-checkpoint.org`, and canonical R5.1 Parts IX–XII.

- S0: independently formalize the supported propositional syntax, valuation and seven inference-rule constructors; prove step soundness universally. Preserve ordered operands, nominal atoms and exact child indices.
- S1: prove entailment for arbitrary finite accepted derivations with legal earlier references and exact reachable open-premise accounting. Separate entailment from premise satisfiability/non-vacuity.
- S2: connect formal syntax and acceptance to Gesso's actual executable parser/normalizer/checker. Finite mutation and differential tests establish only bounded correspondence, not a universal transfer theorem.
- S3–S4 and physical refinement: remaining production transfer obligations. Keep them open until applicable evidence exists. Proof of abstract Claim or reservation rules is not proof of installed XTDB/browser behavior or admission of a complete application.

## Running and qualifying

Use Gesso's actual `.github/workflows/ansatz-assurance.yml` as the canonical executable regression recipe: Java 21, pinned Clojure CLI; dynamically discover the pilots, load Init, execute the pilot and adjacent rule/transition regression namespaces. At the inspected snapshot, the workflow uses `clojure -M:typed:ansatz <runner-script>`, requires at least 14 pilots and 193 tests, and rejects failures/errors. These are floor checks, not the complete proof-obligation denominator. An individual existing entry point is `clojure -M:ansatz:typed:test -m gesso.assurance.ansatz-reservation-pilot` (as documented in that pilot). Prefer the actual CI recipe and verify alias handling on the current head.

For offline execution obtain the pinned expanded dependency archive, including `:dev:test:formal:typed:ansatz`; preserve ordinary/CLJS classpath separately. Fetch a compatible theorem store or Lean installation only if required by the actual obligation. Do not claim a proof was run merely because the source exists. No tests, upstream builds or independent kernel soundness checks were run in preparing this note. The uploaded newer source is reference material, not a qualified replacement for Gesso's pin.
