# Typed Clojure — source-backed checking context

Typed Clojure is an opt-in static checker for selected real Clojure
source boundaries, not a replacement language for Gesso authors, a
proof kernel for arbitrary business predicates or a production
authority mechanism. See [ansatz-context.md](ansatz-context.md) and
[recife-context.md](recife-context.md) for separate proof mechanisms.

## 1. Version, invocation and dependency scope

Gesso application-assurance 2a24e3a55b72664dc7b6d289edb4f5706bf05b94
declares org.typedclojure/typed.clj.checker 1.4.0 via :typed with test
extra-paths. Public checker usage in the inspected checks is typed.clojure.
Keep analyzer/checker dependencies off ordinary runtime and CLJS classpaths.
Upstream project: https://github.com/typedclojure/typedclojure .
Inspect the exact pinned artifact before depending on additional checker
APIs; M07 did not audit its upstream implementation.

Start with bb.edn's bb test:typed and .github/workflows/typed-clojure.yml.
The opt-in task invokes individual source check entry points with
clojure -M:typed -m <namespace>, followed by a selected shared-boundary
JVM regression using :test. The wider workflow also runs adjacent JVM,
Biff/XTDB integration and portable Node checks. These are different
observations, not one universal type or semantic theorem.

## 2. Nominal identity is more than a map shape

The original typed nominal identity checker is
test/gesso/choreo/typed_nominal_identity_check.clj. It inspects the
actual source of its selected pilot/production functions and checks
ordinary definitions. Its categories include Principal, Actor,
Authority, Host, CommandId and ExecutionId. Similar textual values
do not make these categories interchangeable.

The checker reads source forms using the JVM reader feature, demands
exactly one matching original function definition, and includes
checks using configuration {:max-processors 1 :check-form-eval :never}.
It separately audits native runtime preconditions of independently
invokable pilot stages. A type hint is not a runtime guard. Do not
replace ordinary defn with an invented mandatory typed DSL, or infer
that a source check changes the runtime representation automatically.

Typed Clojure can distinguish categories and declared structural
types in checked code. It cannot decide that two CommandIds refer
to the same command, that a Principal is currently authenticated,
that a handle is issued and current, or that the original producer
and consumer share the same semantic subject. Preserve runtime
identity, registry/provenance, freshness and subject checks. A
same-category wrong-subject value is an important negative case.

## 3. Existing assurance source checks

The current bb test:typed gate covers these selected source families
in test/gesso/assurance/:

| Check family (typed_*_check.clj) | Navigation |
| --- | --- |
| Admission boundary | typed_admission_boundary |
| Dependency graph and application dependency | typed_dependency_graph, typed_application_dependency_node, typed_application_dependency_closure |
| Induction | typed_induction_dependency_node, typed_induction_dependency_closure, typed_inductive_report_bound_handles |
| Operation interfaces | typed_operation_interface_derivation, typed_operation_interface_composition, typed_operation_interface_provenance |
| Writer observations and final reporting | typed_application_writer_coverage, typed_application_assurance_report |

Inspect the exact current inventory in bb.edn and each selected file;
other typed checks exist and not every file is necessarily a separate
entry point in the gate. Do not infer complete source coverage merely
from a list of checks.

The inspected typed_application_assurance_report_check.clj checks
original public report functions against nominal ApplicationDependencyHandle
and source-backed producer types. It imports the independently checked
exact HMap return types of the dependency, composition, provenance and
writer checks, rather than treating all of them as Any or a vague map.
It audits fresh acquisition/recheck paths and non-authority output fields.

The report is still copyable data, not a proof, certificate or live
authority. Registered-category identity and subject freshness are
runtime obligations. The source explicitly excludes writer completeness,
universal kernel soundness, physical/browser correspondence and
assumption discharge. Retain these negative dispositions when
strengthening the type boundary.

## 4. Source-backed checking and negative controls

Read actual source definitions, annotations, producer/consumer types
and current call paths. Prefer checking the original body over a
lookalike test-local implementation. Record the exact selected source,
checker version/configuration and checked subjects.

When changing a typed boundary, cover positive composition and
nearby wrong-category and same-category/wrong-subject cases. Ensure
mutants fail for the expected type or semantic reason, not merely
because of missing imports or malformed fixtures. Avoid using broad
Any, unchecked casts or synthetic replacement functions to bypass
the intended check. If a genuine limitation requires an opaque boundary,
keep its explicit contract and residual assumption visible.

Separate static failure, runtime contract failure, semantic guard
rejection and unknown physical outcome. A type annotation never
turns an untrusted client value into authority. Source-checked types
are useful in dependency closure and operation interfaces but do not
establish the completeness of the original semantic obligations.

## 5. Gesso rule typing and correspondence are separate

Gesso has its own closed rule language, rule typing, proposition
and transition judgments. These are not synonymous with Typed Clojure.
R5.1 09.05 defines rule typing as establishing Boolean meaning and
safe reads under declared reader types and branch refinements; it
also defines different judgments for evaluation, derivation, induction,
distributed admissibility, projection and composition.

The historical doc/gesso-assurance-s1-typed-semantics-checkpoint.org
(v1350) accepts a restricted typed-semantic foundation while leaving
universal S1 correspondence open. Its independent typed rule model
distinguishes absent, present nil, and present false/non-nil fields.
A runtime short circuit that avoids an invalid read in one input does
not make an otherwise inadmissible expression statically valid.
The general desired theorem connects production-admitted expressions
under well-formed bindings to a defined independent interpretation
and equal evaluation, not merely matching samples. Its historical
checkpoint is not the official Lean S1 derivation theorem.

Treat refinements, effect/continuation usage and nominal identity as
the exact implemented contract or stated design obligation, not
proof that Gesso is already a fully dependent, refinement or linear
type system. Do not invent annotations or supported type operators
without inspecting the pinned tool and real Gesso definitions.

## 6. JVM, CLJS and physical checks

The current typed-clojure.yml runs Java 21, bb test:typed, adjacent
JVM tests, source/issued XTDB seam and checked Biff lifecycle tests,
and real-XTDB signed erase/history and restricted writer controls.
Read the workflow's precise selections. A locally generated signature
or typed value is not evidence of original physical event capture.

The workflow also audits the portable Choreo inventory, builds the
complete selected portable corpus for Node 22 and compares JVM/Node
identity, transition and wire observations using the checked scripts.
This is cross-runtime execution evidence at those observed subjects;
the JVM static checker is not itself a CLJS theorem checker, and Node
does not replace real Chromium/HTMX or installed physical qualification.

## 7. Provenance and limits

M07 inspected the two original source-backed check files above,
deps.edn, bb.edn, typed-clojure.yml and the historical typed-semantics
checkpoint at Gesso 2a24e3a55b72664dc7b6d289edb4f5706bf05b94. The
source inventory and workflow identify other check families, not an
audit of each body. R5.1 09.05 and 10.12 at
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893 supply the judgment/evidence
distinctions. No checker, JVM, Node, provider tests or upstream
artifact verification were executed for this documentation update.
