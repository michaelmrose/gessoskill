# XTDB — selected backend and correspondence context

Read [biff-context.md](biff-context.md) for system, FX and Graph conventions.
XTDB 2 is the authoritative database provider selected by Gesso. This note
distinguishes the actual integration from the intended backend contract.
Use [SKILL.md](SKILL.md) for evidence authority and current source retrieval.

## 1. Dependency and release status

At Gesso application-assurance
2a24e3a55b72664dc7b6d289edb4f5706bf05b94, deps.edn pins XTDB API, core and
AWS to 2.2.1; com.biffweb/xtdb is a local source dependency at
vendor/biff-xtdb, not the upstream 2.0.7 JAR. Check both root and vendor
deps.edn and the actual resolved artifacts for a new revision.

The vendor README identifies the original source as copied from Biff XTDB
2.0.0 JAR SHA-256
2e494a62b6a32787a07522e72058286cec0960050e6dc545157fa6e8c59b3c53
under MIT. It records modified transaction submission and KV/system
startup, and matching Biff 2.0.7 and Nippy 3.10.0 dependency declarations.
The original JAR digest is provenance, not the identity of the modified
source dependency.

**The vendor README explicitly limits this adapter to migration/testing.
It says not to release Gesso until it is replaced with a separately
published, qualified adapter (preferably upstream).** Do not interpret
a green build, version pin, source digest or a successful embedded test
as removal of that blocker. Runtime compatibility and the new resolved
artifacts still require verification. Preserve old provider identity pins
for their actual subjects. Do not qualify replacement artifacts by
changing expected hashes. Remote storage and general schema startup
remain listed as open verification topics. This is a source-level
observation of the current release constraint, not a new release decision.

Do not reintroduce XTDB v1 Datalog/listener assumptions. Relevant upstream
documentation and source: https://docs.xtdb.com/ and
https://github.com/xtdb/xtdb . Consult the exact pinned provider
implementation and supported operation fragment when needed; generic
documentation does not establish physical correspondence.

## 2. What the vendored adapter actually does

The public namespace is com.biffweb.xtdb. Its source and implementation
are inside vendor/biff-xtdb/src/com/biffweb/xtdb.clj and xtdb/impl/.
Inspect this source before following upstream advice.

| Function or boundary | Observed behavior |
| --- | --- |
| q | Formats query through util/format-query; uses pool or node; context snapshot-token overrides the corresponding query option |
| execute-tx | Expands Biff custom ops, validates put/patch docs with Biff core, calls xt/execute-tx, then optional poll and on-tx callbacks; returns provider result |
| submit-tx | Expands/validates operations, uses a same-connection submission/token lookup, optionally queues a poll; returns map containing tx-id |
| authorized-write | Reads before state, constructs operation diffs, invokes authorization callback, then submits if truthy |
| schema-module | Registers column schemas and contributes Graph resolvers and authorize function |
| module | Starts node, KV schema verification, connection pool and listener; exposes context keys and FX handlers |

The asynchronous compatibility patch in impl/tx.clj calls public
xt/submit-tx with a connection and then executes SHOW LATEST_SUBMITTED_TX
on that same connection. It requires a matching non-nil transaction ID
and string await token. The token is for listener polling, not part of
the public submit-tx return. A failure to retrieve the token after
submission does not establish that the submission was rejected. The
README attributes this change to removal of an upstream protocol
function in XTDB 2.2.1; the exact upstream XTDB removal was not
independently audited here.

Biff's custom :biff/assert-unique expands to an ASSERT count-at-most-one.
:biff/upsert performs an acquisition query, constructs existence/absence
assertions, put/patch operations and uniqueness assertions. Inspect
their exact guards before relying on them for additional domain
predicates, frames or concurrency protection.

The adapter validates put/patch documents, not arbitrary semantic
transitions or writer coverage. Its authorized-write calculates diffs
from separate queries, calls :biff.xtdb/authorize and then submits.
It does not automatically transform all authorization dependencies into
transaction-internal assertions; supported operations are put/patch,
delete and erase (after expansion). Do not rely on pre-read policy
approval as proof of current authorization at incorporation. Use
Gesso's admitted protected operation path and actual guards.

impl/kv.clj checks information_schema for the KV table's required
columns, creates the table if absent and rechecks, and refuses a partial
existing schema pending explicit migration. impl/system.clj performs this
before exposing the pool/handlers and attempts cleanup of acquired
node/pool on startup failure. The KV value codec uses Nippy fast-freeze/
fast-thaw; the dependency update is not proof of all deserialization
security. Startup coverage is not equivalent to a general schema or
distributed topology qualification.

The Biff poll/listener mechanism checks latest completed system time,
waits on submitted token where supplied, and invokes on-tx hooks. It
is not Gesso's source-owned durable semantic outbox or an authenticated
per-command receipt. Generic time notification does not establish which
domain changes occurred or whether a browser received them. Callback
failure after a provider operation may create uncertainty for callers;
inspect the boundary rather than treating an exception as definite abort.

## 3. Gesso transaction construction and execution

src/gesso/model/tx.clj defines generic plan composition with commands,
guards, assertions and semantic changes. tx/prepare normalizes, validates
and formats the actual XTDB operations, using Biff core schema validation
without depending on Biff private transaction namespaces. Execution is
through Gesso Live, not a universal call to Biff authorized-write.

Relevant navigation (paths verified in the reviewed source inventory):

| Boundary | Source |
| --- | --- |
| Plan/guards/SQL formatting | src/gesso/model/tx.clj |
| Canonical commands | src/gesso/model/command.clj |
| Canonical transaction-site declaration | src/gesso/model/canonical_transaction_site.clj |
| Read/write adapter and progression | src/gesso/live/consistency/xtdb.clj |
| Live execution and publication | src/gesso/live/core.clj |
| Durable outbox | src/gesso/live/outbox/ |
| Controlled physical diagnostic | src/gesso/model/tx_refinement_xtdb.clj |
| Backend contract and origin | src/gesso/assurance/reference_xtdb_provider_contract.clj, reference_xtdb_artifact_origin.clj |
| Submission and guard correspondence | src/gesso/assurance/proof/xtdb_restricted_submission_gateway.clj, xtdb_conditional_guard_admission.clj |
| Writer coverage | src/gesso/assurance/proof/application_writer_coverage.clj, physical_writer_inventory.clj |
| Retained history/envelope | src/gesso/assurance/xtdb_source_log.clj, xtdb_envelope.clj |

These are navigation hints, not a claim of reviewed behavior in every
listed namespace or installed use of every mechanism. Follow the actual
route, command, transaction and worker invocation chain.

For the normative meaning consult R5.1 04.01, 04.04–04.08, 04.11 and
10.05–10.07. Four footprints (10.06) must remain distinct:

1. Semantic guard dependencies, including current authority, other
   documents, absence and aggregate conditions.
2. Abstract assigned fields and preserved frame, including presence
   versus absence.
3. Physical mutation footprint, including whole-document replacement,
   provider-side effects, command records and outbox intents.
4. Conflict/protection footprint, including the competing writers and
   constraints required to preserve the guard and frame.

A Claim depending on Membership, Organization and an absent active
assignment need not rewrite those facts. It must protect the relevant
conditions at incorporation. Whole-document put-docs can change fields
not in an abstract delta; do not mistake it for a field-level patch or
equate absent with nil. SQL null/encoding/time semantics need explicit
correspondence. A prior query, type check or request preflight does not
eliminate the race with other writers.

For an outbox-enabled model plan, tx/transact-with-outbox! passes a
separate publication declaration to the Live boundary; the corresponding
absence guards and pending intent documents join the same physical
transaction. An intent committed is not a delivery acknowledgement.
Do not use a domain-only prepared operation as evidence of the complete
physical write footprint.

## 4. Authoritative basis and outcome

The consistency namespace documents narrow public XTDB q/plan-q,
submit-tx/execute-tx wrappers, diagnostic capture, explicit consistency
options, progression and trusted provider comparison. It explicitly does
not use v1 transaction listeners, open-tx-log, a mutable await-token
source, or direct setAwaitToken/getAwaitToken calls. The provider itself
may mutate DataSource await state; do not infer that application contexts
therefore share safe request-specific consistency.

The adapter doc recommends execute-tx! when a dependent immediate read
needs a write-derived basis: it describes the system-time of the returned
transaction key as a source for explicit snapshot-time. submit-tx!
exposes submission metadata, not a complete read basis by itself.
Read current helper definitions and provider types before relying on
these descriptions: an execution result must be classified for actual
commitment, not merely treated as a successful return.

Use the R5.1 vocabulary (04.11):

- AuthoritativeBasis is an admitted backend observation context.
- ProgressionRequirement is a scoped obligation on later acquisition.
- ObservedBasisClaim is an untrusted participant's claim of prior observation.

Identical token bytes do not make these interchangeable. Do not
invent ordering arithmetic on opaque tokens or turn a browser token
into authorization or evidence of delivery. Validate provider,
database incarnation, scope and requested consistency mode; fail
according to declared handling when unsatisfiable. Keep domain
revision, transaction ID, system time, valid time, command and
transport attempt identities distinct. Advance of a basis due to an
unrelated write is not itself a conflict with domain guards.

Separate definitive rejection, definitive commitment and uncertain
submission/transport outcome. A timeout, lost response, token lookup
failure or callback failure does not prove absence of incorporation.
Use stable logical command identity and the admitted reconciliation
contract; do not blindly submit a second mutation on ambiguity.

## 5. Evidence and provider premises

The reviewed src/gesso/assurance/reference_xtdb_provider_contract.clj
explicitly defines OPEN provider requirements, not proof or trust
acceptance. Its selected subject is the embedded single-node mapped
Claim fragment on XTDB 2.2.1. It names reviewed API/core artifact digests
and eight property groups: decoded assertions, ordered transaction
basis, put replacement, commit/abort, worker clock, pinned read,
retained history, and valid-time boundaries. Those are required
properties. Reading the contract does not establish them.

reference_xtdb_artifact_origin.clj checks representative class code
sources, unique visible source resources, local JAR digests and
certain Var-root identities. Its result explicitly does not establish
loaded provider identity as a whole, generated Clojure bytecode,
complete closure, runtime integrity or provider semantics. Do not
upgrade origin observation to executing-code attestation or discharge.

tx_refinement_xtdb.clj describes a controlled write-performing
diagnostic. It constructs a reference prestate from actual reads,
submits operations from tx/prepare, reads again and compares. It
requires exclusive control of tracked targets and identifies remaining
assumptions. Before/after phases are separately pinned; neither is
necessarily the actual transaction-internal snapshot. Even optional
ledger-window and repeatability observations do not prove general
serialization, complete authorization or production execution
correspondence. Do not invoke this diagnostic against live application
data merely to inspect it.

R5.1 04.11 and 10.13 require claim-indexed backend assumptions,
representation/temporal correspondence, atomic publication,
protection, command exclusion, outcome interpretation, read visibility,
durability/recovery and writer coverage. Identify the actual serving
assembly, installed callbacks, exact provider, artifact/configuration,
connection, subject and open premises. Evidence at an abstract or
controlled boundary cannot certify an unobserved writer. Do not
exclude administrative, background or external writers from a
claimed complete universe without justification.

For a change, inspect the existing tests for the exact seam, including
negative/competing-writer cases. Distinguish focused model tests, real
embedded provider observations, managed Operational qualification
and release admission. Use the pinned classpath and actual profile;
do not bypass a mandatory provider requirement when dependencies
cannot be resolved.

## 6. Review provenance and limits

M06 inspected the Gesso root and vendor dependency declarations,
vendor README, public XTDB wrapper, impl/tx.clj, impl/authorize.clj,
impl/kv.clj and impl/system.clj; selected model/Live code and the two
reference provider contract/origin files at
2a24e3a55b72664dc7b6d289edb4f5706bf05b94. R5.1 sections 04.01, 04.10,
04.11, 10.06 and 10.13 were consulted at
fe08c4f1fa5c64ef9f666fad12f7b47d7e4fc893. Other listed source paths are
navigation hints. No exact XTDB upstream source/JAR audit, provider
execution, transitive resolution, proof discharge, compatibility
qualification or release qualification was performed. This documentation
does not change the implementation or the accepted design.
