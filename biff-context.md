# Biff — Gesso dependency context

Biff supplies ordinary Clojure infrastructure for system assembly, effects
and graph queries. Gesso owns application construction, source-derived
semantics, authoritative operation realization, Live/Choreo and assurance.
This document is a navigation aid, not an API substitute or a certificate
of Biff correctness. [xtdb-context.md](xtdb-context.md) owns the selected
backend and vendored adapter discussion.

## 1. Resolve versions and source identity

Read Gesso's actual deps.edn before choosing a dependency source. At the
M06 implementation baseline (application-assurance commit
2a24e3a55b72664dc7b6d289edb4f5706bf05b94, after v3776), the root pins are:

| Artifact | Declaration |
| --- | --- |
| org.clojure/clojure | 1.12.5 |
| com.biffweb/core | 2.0.7 |
| com.biffweb/fx | 2.0.7 |
| com.biffweb/graph | 2.0.7 |
| com.biffweb/xtdb | local/root vendor/biff-xtdb |
| com.xtdb/xtdb-api, xtdb-core, xtdb-aws | 2.2.1 |
| com.taoensso/nippy | 3.10.0 |
| com.taoensso/encore | 3.173.1 |
| com.taoensso/truss | 2.5.1 |

The Biff 2.0.7 upstream source revision is
[5a41f2120ca9cb6925165dbe5467e9524756d127](https://github.com/jacobobryant/biff/commit/5a41f2120ca9cb6925165dbe5467e9524756d127),
whose subject is "2.0.7: address Nippy vulnerabilities". The core, FX and
Graph source files discussed below were fetched at that exact commit.
This is source-revision identification, not a byte check of the resolved
JARs or attestation of loaded code. Do not silently move to the newest
upstream branch or a different artifact version.

Upstream repository: https://github.com/jacobobryant/biff ;
documentation: https://biffweb.com/ . Consult exact-version source and
artifact manifests when a change depends on provider behavior. Biff 2
uses modular com.biffweb.* namespaces. Its upstream SQLite and Datastar
defaults are not reasons to replace Gesso's XTDB and HTMX architecture.
The older Biff 2.0.2, XTDB 2.2.0-beta1 and Biff 2.0.6 context pins have
been superseded; retain historical provider identities in evidence where
they describe the actual historical subject.

The ordinary, formal, Typed Clojure, Ansatz and Aleph qualification
classpaths are deliberately distinct. Read deps.edn and the exact selected
gate. A dependency upgrade, even a security-motivated upgrade, can change
the subject of a previously reviewed artifact, proof premise or qualification.
Do not copy historical digests into new evidence.

## 2. Core system and lifecycle

Upstream paths relative to the Biff source checkout:

- libs/core/src/com/biffweb/core.clj
- libs/core/src/com/biffweb/core/impl/system.clj
- libs/core/src/com/biffweb/core/impl/validation.clj

The core provides module/system lifecycle and registry/validation
infrastructure. Modules contribute :biff.core/init, and lifecycle modules
declare qualified :biff.core/id, :biff.core/start and optionally
:biff.core/stop. The inspected 2.0.7 system implementation validates
module IDs and start order, refuses overlapping module init keys, and
threads a system map through the declared starts. Init functions receive
the modules Var; default on-tx dispatch also reads that Var. The explicitly
supplied initial system is merged after module initialization. Review
overrides and changing Var identities where a checked assembly depends
on them.

Successful starts with a stop callback compose :biff.core/stop-system in
reverse order. The native implementation does not catch arbitrary later
start failure to roll back all prior starts. A throwing stop callback can
prevent subsequent stops. Neither traffic closure nor generation fencing
follows from ordinary Biff startup. These must be provided and observed
at the selected Gesso host boundary.

Current Gesso navigation:

| Path | Responsibility |
| --- | --- |
| src/gesso/live/application_preflight/biff.clj | Internal canonical Ring/Hiccup wrapper and Biff handler installation |
| src/gesso/live/application_preflight.clj | Public application construction and preflight boundary |
| src/gesso/live/outbox/biff.clj | Checked opt-in single-node outbox lifecycle |
| src/gesso/assurance/proof/checked_biff_http_module_assembly.clj | Checked module assembly |
| src/gesso/assurance/proof/checked_biff_http_application_configuration.clj | Checked application configuration |
| src/gesso/assurance/proof/checked_biff_host_adoption.clj | Host adoption boundary |

The internal preflight wrapper checks the current assembly and guards
actual Hiccup bodies before gesso.http serialization. Its own docstring
excludes arbitrary pre-serialized HTML, later handler replacement and
server modules ignoring :biff.ring/handler. Do not present this wrapper as
complete installed-server or route coverage.

The outbox Biff integration validates provider availability and module
ordering; its worker starts after Live and XTDB and drains before they
stop. Its checked startup has additional rollback handling and retains
retryability when drain/rollback cannot complete. These are actual
Gesso-owned lifecycle contracts; direct biff/start does not establish them.
Read the real implementation and race/failure tests before modifying them.

## 3. FX: effects and explicit value flow

Public namespace com.biffweb.fx, commonly aliased fx. At the reviewed
upstream commit inspect:

- libs/fx/src/com/biffweb/fx.clj
- libs/fx/src/com/biffweb/fx/impl.clj
- libs/fx/src/com/biffweb/fx/impl/pipeline.clj (when pipeline details matter)

machine/defmachine create a callable with named states including :start;
calling without arguments returns the state map. pipeline/defpipeline
provide sequential states, optional initial effects and early return.
module contributes dynamic handler lookup from the modules Var.

Important actual machine behavior in 2.0.7:

- :start receives ctx and invocation arguments (and an optional initial
  effect result). A subsequent state receives ctx and the previous output
  map, not the original invocation arguments automatically.
- Each step injects :biff.fx/now, :biff.fx/seed, individual UUID seeds and
  lazy random UUID sequences into the state-function context. The
  interpreter invokes effect handlers with the original machine context
  and explicit effect arguments, not that merged per-state context.
- A vector is recognized as an effect when its first value exists in the
  resolved handler map. An arbitrary vector is not necessarily an effect.
  An unknown handler in an ordinary value position does not automatically
  receive the same validation as an explicitly selected initial handler.
- :biff.fx/seq processes its ordered entries before the other recognized
  effects in the result map. Within a map, do not rely on iteration order
  for dependent effects. Results from ordered entries are merged into the
  step output; subsequent state input is that output.
- :biff.fx/next chooses the next state, :biff.fx/return exits; both cannot
  coexist in the evaluated result. Non-map returns are normalized into
  a return value by the inspected step implementation.
- uuid4 and uuid7 take explicit seeds (plus time for v7) and return a UUID
  and next seed. The default interpreter's fresh clock/random injection
  is not the same thing as deterministic explicit invocation.
- The 2.0.7 implementation contains :biff.fx/swap! and excludes lazy UUID
  sequences from injected exception diagnostics. Avoid assuming an
  arbitrary effect failure is rollback or that diagnostics are safe to
  disclose without reviewing their contents.

This explains a recurring integration trap: directly invoking a state
function or reading :biff.fx/now inside a handler can differ from actual
machine execution. Bind required clocks and inputs explicitly at the
correct semantic boundary. Do not solve missing-context defects by
trusting client-supplied privileged fields.

R5.1 Part IV section 04.10 (FX value flow and lifecycle) requires explicit
value/effect dependencies, capability provenance and defined completion.
Treat ctx as a capability-bearing environment, not a second mutable
domain state or a hidden accumulator. Authentication at entry does not
freeze mutable authorization. Enqueue or handler return is not necessarily
authoritative completion. Biff's machine interpreter is infrastructure;
its sequencing alone is not transactional atomicity, choreography
knowledge, logical-command identity or proof of source-derived semantics.

## 4. Graph: queries, declarations and observation

Public namespace com.biffweb.graph, commonly graph. At the reviewed
upstream commit the public graph.clj provides query->ast, resolver,
defresolver, new-ctx, query, module, fx-handlers and uml. For deeper work
inspect libs/graph/src/com/biffweb/graph/impl/ (ast, resolver, ctx, query,
validation where present) at that same revision.

resolver builds a declaration with input/output query ASTs, a qualified
ID and resolve function, plus optional batch support. The public resolve-fn
takes ctx and input; the wrapper obtains input from :biff.graph/input.
defresolver can also construct an FX machine or pipeline. new-ctx applies
middleware, validates and indexes resolvers; public query accepts explicit
starting data and desired query, and may use :biff.core/wrap-db-snapshot.
The module collects resolver/middleware declarations and installs
:biff.graph.fx/query. The public 2.0.7 query doc describes unresolved
request attributes as producing :biff.ring/status 400 in exception data.
Inspect actual resolution behavior before relying on fine-grained error,
cache or batch semantics.

Graph input/output declarations describe resolution dependencies and
shapes; they do not prove all hidden reads, authorization, freshness,
temporal scope, purity, cache ownership or resolver correctness.
A query result does not confer authority to write, or become a remote
participant's knowledge absent an admitted acquisition/communication.
Check effective resolver identities, installed context and snapshot scope.

Gesso's src/gesso/model/core.clj compiles declarative entity descriptors
into persisted-column/schema plumbing, by-ID and equality lookups, document
Graph projections and conventional single-document FX operations. Malli
map entries opt into generated projections with :gesso.model/graph (true
or a keyword alias). Complex relationships and workflows remain ordinary
application code using shared model command/transaction primitives.
The model compiler is not the entire language or a universal proof that
a resolver is complete.

R5.1 04.01 (model integration) makes model public core the semantic
boundary. Choreography consumes public model interfaces rather than
reaching into other models' private schema, domain, graph or FX internals.
The suggested namespace layout is conventional; dependency discipline
is normative. HumanHelp policy remains HumanHelp-owned.

## 5. Model transaction and assurance integration

Start with src/gesso/model/command.clj, core.clj and tx.clj. The inspected
tx namespace uses a plan containing :commands, :guards, :assertions and
:changes. Commands describe mutation and ordinary preconditions; guards
protect decision-relevant documents even when they are not mutated;
assertions express other conditions; changes describe semantic Live
notification. This namespace does not choose domain transitions or
authorization policy.

tx/prepare normalizes plans, translates operations, performs Biff core
validation of put/patch documents and formats HoneySQL assertions.
It does not execute the transaction. tx/transact! delegates the prepared
operation to Gesso Live's transact-and-notify! and preserves the returned
consistency-aware context. A Biff listener poll is an optional post-commit
latency hint; its failure does not turn commitment into rejection.
tx/transact-with-outbox! adds a separately declared trusted publication
contract to the Live execution path; intent records/guards belong in the
same physical transaction. Domain-only prepare is not its complete
physical footprint, and suppressing immediate dispatch does not suppress
durable intent recording.

The Biff/XTDB native authorized-write wrapper is not automatically the
Gesso protected operation boundary. See xtdb-context.md for the exact
vendored behavior and the distinction between pre-read authorization and
transaction-protected predicates.

Source-shaped effects and Biff schema validation do not prove that the
installed HTTP route, handler, graph resolver, writer or worker consumed
the checked declaration. Identify the actual invoked functions, exact
assembly and provider, transaction guards, outcome correlation and
competing writers for the claim. Preserve diagnostic/physical observation,
checked semantics and conditional proof distinctions.

## 6. Provenance and limits

M06 inspected Gesso deps.edn, model core/tx, Live XTDB consistency,
Biff preflight/outbox lifecycle and the vendored XTDB adapter at
2a24e3a55b72664dc7b6d289edb4f5706bf05b94. Upstream Biff FX public and
interpreter source, Graph public source and core system implementation
were fetched at 5a41f2120ca9cb6925165dbe5467e9524756d127.
Relevant R5.1 sections were inspected at Gessoplan
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. Further Graph internals,
pipeline implementation, all core validation internals, actual artifact
resolution and executable integration were not audited here. No dependency
upgrade, tests or provider qualification were performed. These identities
record the review basis, not future retrieval defaults.
