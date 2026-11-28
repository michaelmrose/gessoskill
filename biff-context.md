# Biff — Gesso dependency context

Purpose: compact seed for Gesso development conversations, not a substitute for exact-version source inspection or a claim of verified Biff correctness. Retrieve individual implementation files only when a revision depends on them.

## Identity and version discipline

- Upstream: https://github.com/jacobobryant/biff ; documentation: https://biffweb.com/
- Supplied `biff.tar.gz` checkout: commit `bb789b6bdd2008767f6649865c7e8174e1832d5e`, dated 2026-11-12, subject `2.0.6` (changelog release date 2026-11-11).
- Gesso v2930 snapshot (`typed-clojure`, `deps.edn`): `com.biffweb/core`, `com.biffweb/fx`, `com.biffweb/graph` **2.0.2**; `com.biffweb/xtdb` **2.0.0**, excluding its transitive core/fx/graph; XTDB API/core/AWS **2.2.0-beta1**. Clojure 1.12.5; Java 21 minimum for Biff 2.0.1+.
- The supplied checkout's Git history contains release commits [2.0.2 (`f83523df0827af9af3ebd4b9fb42a7f1381a0c02`)](https://github.com/jacobobryant/biff/tree/f83523df0827af9af3ebd4b9fb42a7f1381a0c02) and [2.0.0 (`f0c9627`)](https://github.com/jacobobryant/biff/tree/f0c9627). Prefer those revisions or actual pinned JAR source for correspondence investigations. Release-commit identity does not establish JAR byte correspondence.
- Do not silently upgrade or substitute the newer checkout for pinned libraries. The 2.0.6 checkout's XTDB library declares XTDB 2.1.0, not Gesso's explicit provider version.
- Later changes include FX exception handling (2.0.5, avoiding OOM on state-function failure), graph/Ring request-query error behavior (2.0.4), and FX `:biff.fx/swap!` introduced after 2.0.2. Do not assume these behaviors exist in Gesso's pinned version.

## Relevant interfaces and source map

Biff 2 is modular. Public namespaces are `com.biffweb.*`, conventionally aliased `biff.core`, `biff.xtdb`, `fx`, `graph` in Gesso. Source paths below are relative to the Biff repository.

| Library | Public interfaces / purpose | Implementation paths |
|---|---|---|
| core | `start`, `stop`, `component-shim`, `register`, `get-registry`, `validate`, `validate-with-ex` | `libs/core/src/com/biffweb/core.clj`; `core/impl/{system,validation}.clj` in same directory |
| fx | `machine`, `defmachine`, `pipeline`, `defpipeline`, `module`, `uuid4`, `uuid7` | `libs/fx/src/com/biffweb/fx.clj`; `fx/impl.clj`, `fx/impl/pipeline.clj` |
| graph | `query->ast`, `resolver`, `defresolver`, `new-ctx`, `query`, `module`, `fx-handlers` | `libs/graph/src/com/biffweb/graph.clj`; `graph/impl/{ast,resolver,ctx,query,validation}.clj` |
| xtdb | `q`, `execute-tx`, `submit-tx`, `authorized-write`, `make-resolvers`, `schema-module`, `module` | `libs/xtdb/src/com/biffweb/xtdb.clj`; `xtdb/impl/{tx,authorize,resolver,system,kv,util}.clj` |
| ring | `make-handler`, `path`, `defpath`, session/CSRF/resource/default middleware, `module` | `libs/ring/src/com/biffweb/ring.clj`; `ring/impl/{server,middleware,path}.clj` |

Other library directories include `authenticate`, `background`, `config`, `run`, `sqlite`, `datastar`, `admin`, `tasks`, `defaults`, `stuff`. Datastar/SQLite are not replacements for Gesso's HTMX/XTDB architecture.

## Lifecycle and effects

Core modules are maps. `:biff.core/init` entries initialize context; `:biff.core/start` modules have qualified `:biff.core/id` values and explicit start ordering. The inspected 2.0.2 system implementation rejects conflicting init keys and missing/duplicate/unknown lifecycle IDs. Start threads the system map through modules; successful starts with stops compose `:biff.core/stop-system` in reverse order. Do not infer automatic cleanup on every partial-start exception, public traffic closure, or generation fencing from Biff alone. Those must be established by the actual Gesso host boundary.

FX machines have a `:start` state and a map of named state functions. Call with `ctx` and arguments to execute; no arguments returns the state definitions. States produce effect descriptions and optionally `:biff.fx/next`; `:biff.fx/return` is an exit. Pipelines arrange sequential states, with optional initial effects and early return. FX recognizes effect vectors via the installed handler map; `:biff.fx/seq` executes ordered entries. Do not rely on arbitrary map key iteration order for dependent effects. Handler execution is not a universal transaction or proof of atomicity.

The inspected 2.0.2 implementation injects `:biff.fx/now`, `:biff.fx/seed`, and lazy random UUID sequences into state-function context. Handler invocation uses the machine context and effect arguments. Thus directly calling a state function, or expecting all injected values in handlers, can differ from actual FX execution. `uuid4` / `uuid7` take explicit seeds (and time for v7), return UUID plus next seed; deterministic generation with those inputs is distinct from fresh per-state injection. The newer checkout has additional seed metadata and safer exception logging; consult pinned source.

Graph resolvers declare input/output query shapes and a function; resolver IDs and optional batching are represented explicitly. `query` resolves requested values using context/resolvers; `module` collects resolvers and middleware and provides the graph FX query handler `:biff.graph.fx/query`. Graph metadata can inform dependencies but does not prove all hidden reads, authorization, temporal scope, purity, or resolver correctness. Inspect resolver and query internals before making stronger claims.

## Gesso-owned boundaries

Start from these Gesso source files, not from a fresh read of all of Biff:

- `src/gesso/model/core.clj`: model integration, Biff FX/graph/XTDB and Gesso Live-aware `q`.
- `src/gesso/model/tx.clj`: transaction construction/validation and guarded writer mediation. Notes identify validation within Biff 2 `execute-tx`.
- `src/gesso/live/application_preflight/biff.clj`: `start-biff-application!` delegates to Biff startup after relevant preflight.
- `src/gesso/live/outbox/host.clj`: managed host `start!` / `stop!`, owner lifecycle, activation and worker boundaries.
- `src/gesso/assurance/proof/checked_biff_http_module_assembly.clj` and `checked_biff_http_application_configuration.clj`: checked assembly/configuration.
- `src/gesso/assurance/example/physical_single_node_http.clj`: physical HTTP fixture.
- `doc/claim-proof-obligation-ledger.org`: current correspondence obligations and exact evidence.

Gesso owns its business semantics, source-derived obligations, admission, protected writer policy, transaction/outcome identity, temporal projection, publication and browser adoption. Biff supplies execution infrastructure. Verify exact installed callback, resolver, route, writer and lifecycle identities as required by the selected assurance profile. A valid abstract operation does not automatically establish real Biff/XTDB execution correspondence. Source inspection is not a proof of arbitrary provider behavior; record environmental premises explicitly.

## Use in subsequent conversations

Read this note as a navigation aid. Consult `deps.edn` at the actual Gesso head before trusting its versions. Fetch only the upstream path at the relevant revision when needed; use supplied offline dependency JARs for executable checks. Keep Gesso's ordinary, formal, and Aleph qualification classpaths separate where required. No need to upload the Biff repository for routine Gesso work. No source changes, upstream tests or artifact equivalence checks were performed in preparing this note.
