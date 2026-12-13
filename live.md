# Gesso Live — invalidation, acquisition and browser realization

Live makes server-rendered HTMX applications responsive while preserving
server/model authority. Its current implementation spans ordinary indexed
invalidation, managed authoritative acquisition, Choreo protocol-v3
optimism, continuity, and a selected single-node durable publication path.

Read [SKILL.md](SKILL.md) for evidence authority, [choreo-context.md](choreo-context.md)
for protocol meaning, [xtdb-context.md](xtdb-context.md) for authoritative
transactions and bases, [application-assurance-context.md](application-assurance-context.md)
for construction and physical correspondence, and [htmx.md](htmx.md) for
low-level markup (pending M11 review). This guide preserves recurring
troubleshooting lessons while distinguishing actual supported mechanisms
from the richer intended R5.1 contract.

## 1. Separate the delivery, authority and adoption boundaries

The basic server-rendered design remains:

    authoritative mutation
      -> declared primary changes / durable publication intent
      -> expanded, scoped advisory invalidations
      -> interested client notification
      -> admitted authoritative acquisition (normally fragment GET)
      -> permitted physical installation
      -> scoped semantic adoption

This is not one atomic success event. An invalidation is neither the
new database state nor a command receipt. Source acceptance is not SSE
delivery; HTTP success is not physical installation; installation of a
card is not adoption of a complete board. A user's deliberate choice
to retain an older board while awaiting Refresh is legitimate policy,
not a broken cache.

Prefer declarative server-rendered UI, scoped notifications, explicit
operation bindings, and framework-owned coordination over page-specific
JavaScript implementing competing protocol state. Client interaction
state and provisional presentation remain useful; they do not become
authoritative domain truth.

Keep the ordinary automatic-refetch and managed acquisition paths
distinct. A low-level SSE listener or direct swap helper is useful for
limited unmanaged cases; it does not inherit the managed application's
proof, authority, progression, or resource ownership guarantees.

## 2. Source-owned Live model and runtime

The public facade is gesso.live.core. The actual model namespace
gesso.live.model validates application-owned data with :scopes, :graph
and :fragments, compiling metadata into Live rules and runtime scopes.
It does not generate routes or own Ring handlers. Fragment render
functions receive one query-result map; put view-specific context in
that map through the query rather than silently changing the render
arity. render-fragment-response requires an explicit response renderer.
Old model :request-policy and :consistency fragment declarations are
intentionally unsupported because the current model does not enforce
them. Vars may resolve dynamically; compile-time checks do not guarantee
later REPL replacements remain compatible.

The actual source responsibilities are:

| Namespace under gesso.live | Responsibility |
| --- | --- |
| core | Public facade; compose runtime, consistency, query/render, transaction and UI boundaries |
| model | App-owned scopes, graph, compiled invalidation/fragment metadata |
| invalidation | Expand declared primary changes using application rules |
| dispatch | Bounded synchronous/asynchronous job execution |
| source | App-local hot Manifold source, indexed interest and coalescing |
| flow | Cold per-client Missionary flow, optional relief/coalescing |
| transport.sse | SSE framing, Manifold response stream, cancellation and keepalive |
| fragment | Singleflight, short TTL cache and model-to-UI adapter |
| consistency.xtdb | Provider-specific query/transaction consistency |
| progression, progression.http | Portable requirements and HTTP encoding/binding |
| htmx, ui, continuity | Attributes, Hiccup helpers and continuity description |
| client, oob | Ephemeral targeted client delivery and OOB convenience |
| synced | Simple persisted attribute helpers |

Use public functions and inspect their signatures. The reviewed core
includes create, close!, stats, query-fragment, render-fragment-response,
expand, emit!, emit-many!, submit-expanded!, transact-and-notify!,
live-flow, start-sse!, and synced helpers. There is no need to recreate
these services in a downstream app. The older suggested live-fragment
helper in previous context was conceptual, not an API; actual ui helpers
include ->fragment, fragment-panel, live-script, post-form, post-button
and anti-forgery-input.

Application policy owns authorization, scope identity and change meaning.
The runtime cannot infer every relevant change from arbitrary database
writes. A simple persisted live value is not an excuse to bypass
authoritative model and command contracts.

## 3. Indexed invalidation and coalescing

Writers declare primary changes; invalidation rules say what they imply.
gesso.live.invalidation expands those changes without reading the database
or reconstructing old/new state. Its rules must not fabricate or replace
the transaction-established authoritative progression carried by the
original change.

gesso.live.source normally uses indexed subscribe; only matching
invalidations reach the client flow. A broadcast changes tap remains
for custom predicates, compatibility and tests. flow-for-source is the
normal indexed path; custom interested? predicates may use the older
tap. Do not assume that every connected client receives every invalidation.

When :coalesce-window-ms is positive, the source performs leading-edge
and trailing-edge per-scope throttling: immediate first delivery,
collapse repeat notifications in the cooldown, one trailing delivery.
The latest descriptive invalidation can be retained while progression
requirements are composed conservatively. The objective is freshness
rather than one notice per mutation.

The source has bounded consumer, pending-put, active-coalescing and
diagnostic retention settings. dispatch uses a bounded queue and worker
pool with an explicit overflow policy. Inspect actual options and error
paths; queue acceptance does not guarantee completion. Preserve
interruption and cancellation semantics and ensure optional diagnostics
do not govern semantic decisions.

Conceptual scope examples from earlier work include a store board,
request detail, toolbar, helper queue and user toast region. Choose scope
by affected query/projection and permitted audience. A broad board scope
may subsume finer notifications for that board, but equal token values
do not justify merging different principals, queries or adoption
obligations. Keep interest lifecycle tied to actual owner lifetime.
Do not mistake these illustrative scope names for current HumanHelp APIs.

## 4. Transactions and durable publication

The actual core/transact-and-notify! validates changes, dispatch options
and request progression before execution, executes XTDB operations,
captures transaction-established consistency/progression, attaches
that to primary changes, and optionally emits synchronously or submits
async work. Its :emit accepts :async (default), :sync or false.
The returned context conservatively composes prior request progression
with the transaction requirement; that prior context cannot substitute
for the actual transaction progression on emitted invalidations.

Its post-commit-preparation-failure? and post-commit-delivery-failure?
classifications explicitly identify failures after successful execution.
A committed mutation with failed publication must not be retried as if
it rolled back. For ambiguous provider/transport outcomes use the
admitted logical-command reconciliation path, not the mere absence of
a successful return. See xtdb-context.md and choreo-context.md.

The ordinary source and queue are ephemeral. The selected durable
outbox supplements that path; it is not an automatic property of
all calls to emit! or all database writers.

### Actual single-node outbox stages

1. outbox/prepare! uses independently issued stable UUID intent identities
   and constructs minimal intent records in :gesso_live_outbox plus
   absence guards. The core :outbox option appends those operations to
   the SAME physical transaction as the domain mutation. An :emit false
   choice can suppress immediate notice emission without suppressing
   declared intent recording. An intent is not a speculative basis,
   recipient list, private domain snapshot or completed notice.
2. outbox/discovery and worker/acquire-sweep! discover source-filtered
   candidates and acquire them through the physical boundary. Bounded
   page scans are advisory, not an exhaustive consistent queue snapshot.
   Later sweeps may be needed for work behind the cursor. Errors and
   unknown results do not imply previous acquisitions rolled back.
3. outbox/acquisition/acquire-pending! reads at a freshly captured
   submitted frontier and uses provider-system-time CAS and a durable
   lease. Transaction-time guards reject expired or over-five-minute
   initial leases. reclaim-expired! uses a new lease token and CAS;
   scheduled workers must supply their source identity. The guard does
   not fence external sends.
4. outbox/delivery/dispatch-acquired! uses synchronous dispatch and
   actual source acceptance rather than queue acceptance. The refresh
   basis is the successful lease-acquisition receipt, later than the
   original domain write; it must match the physical row _system_from.
   Reclaim may race with external emission, so acknowledgment is
   separately fenced against the current lease.
5. Guarded acknowledgment records source acceptance and terminal XTDB
   state. It does NOT prove durable SSE delivery, browser receipt or
   adoption. Repeated invalidations are allowed.

This is a recoverable publication-intent mechanism with explicitly
bounded delivery claims, not exactly-once notification. Read the actual
acknowledgment, cycle, lifecycle, reconciliation and host code when
working on retry, drain, fencing or recovery. The Biff lifecycle
integration and provider restrictions are covered in biff-context.md.

The selected host, writer-policy, worker-capture, managed-html,
http-operation, http-fragment, http-sse, http-recovery and physical-
correspondence namespaces add further boundaries. Do not infer that
all deployments use them, that all physical writers are covered, or
that production multi-node recovery is complete.

## 5. Progression and authoritative acquisition

gesso.live.progression owns an opaque basis and orderless set of
required bases. The generic layer may compare exact equality but
must not order opaque values using numbers, timestamps, strings or
arrival order. compose conservatively unions distinct requirements;
exact duplicates collapse. A progression witness has the closed
shape {:from B1 :to B2 :relation :advances}; validation of its shape
and endpoints is not establishment of its truth. The trusted provider
owns that premise. The wire :bases vector does not imply ordering.

R5.1 04.13 requires satisfaction of combined obligations to imply
satisfaction of each original obligation. A provider-specific join
or reduction requires evidence of entailment. Separate acquisitions
may fulfill different obligations without manufacturing a common
snapshot. Preserve scope, disclosure and completion requirements;
two equal-looking basis tokens cannot merge incompatible obligations.

gesso.live.acquisition-preflight describes the managed path:

    managed EventSource open / admitted advisory
      -> adapter-owned fragment refresh
      -> HTMX GET of declared fragment route
      -> progression-bound server authorization/query/render
      -> authoritative projection
      -> browser owner/progression and physical completion checks

The acquisition assembly derives required acquisitions from the
compiled model's change-topic -> invalidated-scope -> fragment graph.
Physical route declarations bind the semantic fragment and stream
to the canonical boundary. The ordinary preflight is relative to
trusted route declarations; it does not prove an arbitrary Ring
handler implements them.

The selected outbox/http-fragment wrapper owns the selected route
methods and binds the canonical fragment renderer. Its trusted
resolve-id selects a scope instance, not authority. The compiled
scope policy authorizes the read with progression bound before
query/render. After serialization the wrapper re-resolves and
authorizes the same scope at a fresh read frontier before handing
off protected bytes. That handoff check is not atomic with future
browser adoption. Inspect exact current response-witness and
provider contracts. Authorization and absence must be scoped;
a card response cannot prove complete board membership.

## 6. Fragment coordinator and browser ownership

The actual browser semantic adapter lives in
src/gesso/live/browser/adapter.cljc. Its pure public boundary is:

    AdapterState x NormalizedEvent -> [next-state effects]

It owns execution/effect generations, target ownership, retirement,
timers, duplicate message suppression, request generations, fragment
refresh coordination, continuity slots, optimistic effect scope and
authoritative progression gates. It rejects browser realization of
a trusted :authoritative Choreo boundary. Effects are plain data;
:diagnostic/ effects are observational only.

The current adapter allows at most one in-flight refresh per logical
fragment. Automatic invalidations may schedule a coalesced successor;
advisory observations record debt, and explicit Refresh admits an
idle generation, not an automatic successor while busy. Queued
refresh intent is separate from the requirement set, so even a
basis-free wakeup can survive an active cycle. Reobserving an exact
canonical requirement already carried by a physically bound request
is idempotent. Distinct bases must not be guessed to subsume one
another.

R5.1 04.15, 06.05–06.07 strengthen the intended coordinator contract:
one logical scope/owner lifetime binds applied authoritative query,
disclosure context, projection/cohort, resource and progression.
Separate debt, scheduling permission, active cycle, successor,
evidence and recovery. Explicit-user Refresh may grant exactly one
read with zero automatic successors. A new advisory arriving during
that read remains debt unless admitted completion evidence satisfies
it. Do not convert a user Refresh into perpetual polling.

The intended completion stages are acquisition, installation
preparation/permission, guarded physical actuation, installation
completion and recorded adoption. An HTTP 200 or beforeSwap
authorization is not a completion witness. Even an afterSwap callback
must be interpreted within the supported physical profile. A complete
board at P18 and an independent card at P19 do not establish a board
at P19. Clearing all debt needs scope-qualified evidence, not an
empty queue or the latest observed token.

HumanHelp's applied authoritative cohort is separate from local
text search, sorting and terminal visibility toggles. The intended
user experience is immediate creator-local correction and advisory
toast/Refresh for others, not automatically moving an observer's
whole board. Use the canonical product requirements and actual
application source for exact scope and options; older board fields
such as q, selected and visible-revision are historical clues, not
guaranteed current API names.

## 7. Physical browser runtime and HTMX

The portable machine owns protocol state. The pure adapter owns
semantic coordination. browser/shell.cljs holds one mutable adapter
state, interprets effects and owns opaque physical resources; it feeds
normalized completion/failure events back. DOM nodes, XHR, timers,
Promises, AbortControllers and captured continuity values never
enter portable AdapterState. The shell cannot independently decide
authority, rollback, semantic completion or stale-owner permission.

browser/core.cljs is the HTMX/document listener owner;
browser/optimistic_htmx.cljs uses its observer seam instead of
registering a competing listener. browser/choreo.cljs, fx.cljs,
runtime.cljs and bootstrap.cljs are integration navigation points.
Inspect actual effect handlers and physical postconditions before
changing the adapter or adding a page-specific callback.

The historical ordinary HTMX SSE pattern remains useful for unmanaged
automatic fragments:

```html
<section id="toolbar-live"
         hx-ext="sse" sse-connect="/events"
         hx-get="/fragment" hx-trigger="sse:live-update"
         hx-target="#toolbar-fragment" hx-swap="outerHTML">
  <div id="toolbar-fragment">...</div>
</section>
```

Keep behavior-owning root stable, replace the inner target. The
named SSE event must match the server event name; unnamed events
are message. Direct sse-swap may be useful for small explicitly
unmanaged content but is not the managed authoritative read path.

For managed acquisition, use the actual htmx/managed-fragment-refresh-attrs,
managed-fragment-refresh-trigger and ui/fragment-panel contracts.
Do not paste the direct SSE-trigger example into a managed fragment
and let it bypass coordinator permission. acquisition.cljc currently
restricts the single-target replacement spec to innerHTML/outerHTML
with a narrow modifier set: immediate swap, disabled transition,
ignoreTitle:true, focus-scroll:false and permitted settle durations.
It rejects replacement content that introduces unadmitted SSE
affordances. Physical inherited attributes, owner and HTMX defaults
are checked separately. Historical show:none advice is useful
for ordinary HTMX but is not in this managed replacement whitelist.

Generic OOB is convenient for secondary toast, counter, validation
or toolbar updates; hx-swap="none" can still process OOB. That
does not make arbitrary OOB/nested/deferred swaps part of the
selected managed single-target profile. Inspect the actual managed
HTML and host restrictions and use only the admitted physical
effect contract. Do not allow an alternate response path to bypass
the same required enforcement.

## 8. Protocol-v3 optimism and recovery

The current optimistic/protocol.cljc defines command, provisional,
authoritative and settlement envelopes, separate command/execution
identities, explicit presence/absence, fact versions distinct from
database bases, and typed correlation. Well-formed wire data is
not authenticated authority.

ui.clj renders inert :data-gesso-live-optimistic action annotations
and response settlement markers. Its :choreo/op option resolves
through the validated render-context operation capability registry.
The browser creates command/execution identities, not the view.
Do not hand-build a weaker request for a missing operation or plan.

The actual optimistic_htmx.cljs bridge order is:

| Event | Bridge responsibility |
| --- | --- |
| htmx:configRequest | Decode annotation; allocate identities; inject encoded protocol-v3 command into collected parameters |
| htmx:beforeRequest | Start projected optimism while cancellation is possible; require synchronous arrival at transport/send |
| htmx:beforeSend | Resolve pending send handoff; HTMX now owns XHR |
| htmx:afterRequest / failure | Correlate by XHR, decode trusted correlated settlement if present, otherwise preserve uncertainty/recovery |

The default command parameter is __gesso_live_optimistic_command.
The bridge requires a synchronous provisional derivation even though
generic browser.optimistic may support asynchronous projectors.
A missing parameter, incompatible plan, absent settlement or
transport failure is not permission to invent a failed authoritative
settlement. The server still authenticates, resolves the trusted
operation, re-authorizes, rereads authority and invokes the model.

The browser.optimistic namespace realizes adapter-selected provisional
installation, terminal disposition and canonical acquisition effects.
It is not a second execution registry. A previous provisional DOM
can be a compensation resource for a failed physical installation,
not a terminal rollback baseline that resurrects retired state.

Useful presentation conventions retained from past work: stable
pending indicators, prevent accidental duplicate actions, do not
leave controls disabled indefinitely on failure, avoid layout jumps,
and replace/correct presentation with justified authoritative data.
Do not equate a visual Confirming pill or its disappearance with
command truth. Distinguish :committed/:already-incorporated/:rejected/
:commit-unknown model outcomes from presentation acceptance,
rejection and uncertainty.

browser/recovery_checkpoint.cljs implements a narrow tab-local,
untrusted storage checkpoint. It refuses overwriting an unresolved
command, correlates exact original and recovery settlements, and
creates a new execution identity for recovery of the same command.
The caller qualifies the outcome; storage is not authority.
It retains read requirements before forgetting the command and
preserves concurrent uncovered debt when compacting an adopted
minimum. Storage failure must not be interpreted as absence.
Do not generalize this narrow mechanism into durable multi-device,
multi-node or arbitrary continuation migration. Retirement revokes
old private rights while separate command/acquisition/cleanup
obligations may survive.

## 9. Continuity, rendering and fragment protection

Continuity preserves browser-local interaction state, not stale
domain truth. The JVM continuity namespace describes desired
capture/restoration; browser/continuity.cljs performs the physical
operation, the shell retains opaque resources, and the adapter owns
slot identity/generation. A delayed restore must not overwrite
a newer capture, target incarnation, owner or local edit. R5.1
05.04 specifies effect-time validation and disclosure constraints.
Optional focus/scroll failure does not retroactively invalidate
a completed authoritative installation.

Preserve stable IDs, selected cards, focus/caret, scroll and open
details where permitted. Outer replacement destroys browser-local
state unless deliberately captured/restored or represented by
server state. Focus restoration can scroll the page; inspect actual
swap path and layout. A continuity root replacement or OOB path
must be explicitly supported. Do not restore a hidden unauthorized
record, obsolete draft or provisional state as authoritative truth.

fragment.clj owns singleflight and short TTL cache for expensive
rendering. Concurrent same-key renders can share the result; the
caller must include every HTML-affecting input in the cache key:
user/disclosure scope, parameters, theme, locale, progression and
other relevant dependencies. An underspecified cache key can leak
or stale data. Strict-fragment-key and other helpers do not prove
the caller supplied every relevant input. Read the actual protection
and cancellation contracts when debugging release, eviction or
singleflight failures.

Separate fragment query/view-data construction, inner Hiccup rendering,
stable wrapper, route and model mutation. Normal fragment reads should
be repeatable GETs and not mutate domain state. Preserve form/anti-forgery
inputs, explicit button type and expected IDs. Use actual ui helpers;
do not manually collect form inputs unnecessarily or bypass managed
operation metadata. Component organization remains a separate topic
in gesso.md.

## 10. Troubleshooting the actual path

Preserve the following recurring failure modes from the original
guide and prior Gesso development; they are debugging leads, not
assertions that the defects remain in the current implementation.

| Symptom | First checks |
| --- | --- |
| SSE arrives but updates work only once | Inspect post-swap DOM; did outerHTML replace the owner of hx-get/hx-trigger or stream metadata? |
| SSE frames arrive but no GET | Check event name, listener, managed coordinator debt/permission, request generation, and actual trigger path |
| GET returns 200 but no change | Check response contract, target ID/owner, effective swap, progression witness, before/after swap and adoption |
| OOB reports missing target | Check live DOM at response time, expected ID and whether OOB is admitted on this managed path |
| Scroll jumps or stale selection | Check root/slot generation, capture/restore timing, focus scrolling and stable keys |
| Claim request has no protocol command | Check :choreo/op, rendered annotation, loaded asset, configRequest and collected parameter |
| Pending UI never settles | Inspect XHR correlation, actual model outcome, settlement decode, timeout/reconciliation and authoritative acquisition |
| FX missing :biff.fx/now | Inspect actual state/handler context and explicit clock binding; see biff-context.md |
| curl stream returns 303 | Confirm authentication/session and expected redirect; unauthenticated curl is not a browser-stream test |
| EventSource interrupted | Distinguish expected teardown from persistent reconnect or subscription-gap failure |
| Behavior differs from edited source | Verify local dependency wiring, loaded runtime bytes, restart/reload and actual installed source |
| DB/pool exception (Connection is closed) | Inspect provider lifecycle and actual server error before blaming HTMX |
| Excessive fanout or stale refresh | Check indexed interests, scope design, leading/trailing coalescing, overflow and retained progression |

Trace in order: original operation and request -> protected transaction
and disposition -> primary changes/intent -> expansion/source -> stream
and subscription owner -> adapter scheduling -> GET and read scope ->
response and physical target -> adoption and residual debt. Do not
jump from a healthy counter or toast to assuming the failing
fragment's owner and route are correct. Keep logs redacted and
correlated by exact identities.

## 11. Testing and distributed direction

Test the actual selected layer and its negative neighbors:

- Model rules, guard/frame and transaction/outbox atomicity.
- Exact scope expansion, source index, coalescing, bounded dispatch,
  backpressure, cancellation, reconnect and lease/acknowledgment races.
- Fragment cache identity, concurrency, progression-bound acquisition
  and authorization including absence and scope mismatch.
- Portable adapter transitions, duplicate/stale callbacks, queued
  refresh, optimistic uncertainty, target generations and recovery.
- Actual HTMX/Chromium post-swap DOM, stable owner, physical completion,
  local edit preservation, real provider and SSE behavior.
- Independent product acceptance: useful successful interactions,
  deliberate advisory Refresh, concurrent changes and recovery.

Use current bb.edn and CI gates. The Node/browser semantic corpus
is useful but not physical Chromium; a deterministic fixture is not
an installed network/provider qualification. See workflow.md and
application-assurance-context.md. M12 owns detailed test execution.

The reviewed source is an app-local indexed invalidation system plus
a selected single-node outbox/host. Prior multi-node designs proposed
node-level interests, hierarchical filters or routing, shared
Valkey-like buses and re-delivery after failure. They are design
history, not implemented topology or a promise of a particular
technology. Resolve the maintained multi-node design before pursuing
it. The intended distributed deployment preserves the single-node
semantic authority, query/progression and recovery contracts.
Do not claim lost-invalidation prevention, failover, global interest
coverage or exactly-once delivery based on an in-process source.
Coalescing/duplicate delivery is only safe for the declared advisory
semantics and retained requirements; it is not a general command
deduplication mechanism.

## 12. Review provenance

M10 inspected the original live.md, actual Gesso application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94, and selected R5.1 normative
units at Gessoplan fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893
(04.13, 04.15, 05.04, 06.05–06.07). Implementation grounding:
namespace descriptions/public definitions of the core runtime,
model, source/flow/dispatch, SSE, fragment, UI, progression,
acquisition, outbox/acquisition/delivery/worker and browser
adapter/shell/optimism/continuity/HTMX bridge; selected actual
acquisition restrictions, fragment wrapper, recovery checkpoint,
and transact-and-notify! documentation. Other paths are navigation
from the source inventory. This is not a full function-body audit,
a new physical/browser or provider qualification, or evidence of
current HumanHelp acceptance. No tests were executed and no
implementation, dependency or canonical design changes were made.
Historical SHAs record the review basis, not retrieval defaults.
