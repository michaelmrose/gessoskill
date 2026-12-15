# Gesso — Git-based revision workflow

Standing development instructions for Gesso and related repositories. This replaces the delivery and installation portions of the old `ins` workflow; it does not supersede the canonical R5.1 architecture. Keep this document stable and keep the changing revision checkpoint in a separate short handover.

## Repositories and authority

- Gesso: `michaelmrose/gesso`, active development branch `application-assurance` (verify at startup). The former `typed-clojure` branch is historical.
- Canonical design: `michaelmrose/gessoplan`, R5.1. Retrieve relevant sections, not the entire plan.
- Ygg/Shard: `michaelmrose/ygg`; HumanHelp: `michaelmrose/humanhelpthird`. Modify these only when the assigned work requires it. Check the current roadmap and scope before extending work to another project.
- GitHub's verified branch head is authoritative for committed code. The local extracted tarball is a testing substrate, not authority over newer commits. Earlier chat output is historical context. Use the actual source, tests, current roadmap and latest entries of `doc/claim-proof-obligation-ledger.org`.

## One `next` = one revision

During authorized Gesso development, `next` includes publication and verification on the active branch. Execute one coherent revision, including related source, tests and necessary documentation. Do not simply announce a future revision. If `next` arrives before work is completed, resume that revision rather than skip ahead; `nextnext` is equivalent to `next`. The global revision counter remains monotonically increasing across project work; reconcile the actual latest revision before assigning the next number. Never reuse a committed number. Multiple related files may belong to a single atomic commit; the former one-file tar restriction is obsolete.

### 1. Establish exact starting state

Complete the [startup check](SKILL.md#3-required-reading-and-task-specific-reading). Use the GitHub connector to read the target branch head, full SHA, recent commit subject and relevant file contents. Compare with the local extracted checkout. If the tar is older, synchronize changed files (including deletions/renames) from the exact remote commit(s) or acquire an exact snapshot. Confirm parent identity and source equivalence before testing. Do not substitute an unrelated branch, assume the connector exposes a shell, or trust a reported SHA without checking. Do not overwrite unrelated local edits. If synchronization fails, stop the commit operation and identify the mismatch.

### 2. Select and implement

Read the next applicable roadmap item and most recent obligation ledger entry. Inspect owning code and adjacent tests first. Prefer the existing semantic interfaces and actual enforcing boundaries; do not introduce parallel implementations merely to ease a test. Preserve original obligation identities, assumptions, negative controls and required positive behavior. Keep ordinary Clojure available, retain explicit effect/authority boundaries and do not silently weaken an assurance profile.

Use focused, complete edits to the local source tree. Maintain namespace/path agreement and idiomatic Clojure. Review files approaching 800–1,000 lines; avoid new files exceeding 1,200 lines without justification. Do not gratuitously split legacy files. Keep one revision's scope small enough to review and test thoroughly, but include necessary coupled changes together. Update the obligation ledger for meaningful assurance changes, distinguishing evidence from discharged propositions.

### 3. Test the candidate before publication

Run the smallest relevant positive and adversarial regression set, plus adjacent gates proportionate to the risk. Use actual production paths for correspondence claims. Build affected artifacts when the claim depends on them. Inspect command, selected test vars/namespaces, exit status and test/assertion/failure/error totals; a zero-test invocation is not evidence. Record exact environment and limits where material. Repair unexpected failures before committing.

Use direct Clojure/Babashka/Java invocations when Ygg, Fish or the repository-integrity helper is unavailable. When using offline dependencies, the classpath must match the selected aliases. See the handover for commands; use the repository's current `deps.edn`, `bb.edn`, `script/gesso_test.clj` and CI definitions as the authority. No claim of a full official gate from a direct subset run. Browser administrator restrictions, missing optional dependencies and unavailable observers remain explicit blocked obligations. Useful independently validated work can be committed with a blocked external lane, but never report it as passed or remove its requirement. Keep logs local; summarize rather than paste thousands of lines into chat.

### 4. Publish one atomic GitHub commit

Read [git-commit.md](git-commit.md). Use the connected GitHub tools directly, not `ins` archives and not an assumed authenticated CLI. Discover available tool schemas at execution time. Prefer a multi-file atomic commit facility if it supports the exact intended changes and parent safety. Alternatively create the required blobs/tree/commit with the exact verified parent, then advance the intended branch only when its head still matches; use the connector's documented compare/expected-head mechanism when available. Never blindly overwrite a ref, force-push, create a new branch, or modify another repository to circumvent a conflict. If the head has advanced, acquire the new state and reconcile/retest before publishing. Include additions, modifications and deletions in the same commit; do not publish one commit per file or create partially installed revisions.

Follow the established commit message format (actual v2930 subject):

```text
Record paired Claim build qualification (v2930)

Capture the actual closed-admission probes and wrong-source refusal,
then correlate the valid host's served assets and original source.
Report selected HTTP startup separately from browser qualification.

Fresh advanced build and 1 paired test, 77 assertions, zero failures
or errors. Executable tree reconstructed and matched to v2929; no
fresh remote clone. Chromium requirements remain unobserved. All
39 general CLM-R2 conditions remain open.
```

Use an imperative capitalized subject, no final period, revision suffix `(vNNNN)`, ideally around 50 characters. Separate body with a blank line and wrap around 72 columns. Explain what changed and why, observed tests and limitations. The example's evidence belongs only to v2930; never reuse its numbers for a new commit. Keep secrets, unrelated working files, caches, dependency archives and temporary test outputs out of commits. Generated artifacts belong only where repository policy requires them.

### 5. Verify and report

Read the remote branch/commit back. Verify SHA, expected parent, revision subject, changed-file inventory and exact contents against the tested candidate (compare hashes or bytes as appropriate, including deletions). A successful API response alone does not establish source equivalence. Ensure the next local baseline represents the verified commit. If publication or verification fails, report the actual state; do not claim completion or issue the next revision until reconciled.

Report concisely: revision and commit link; meaningful improvement; executed tests and actual results; blocked/unrun lanes and remaining obligations; next logical task. Never treat an environmental premise, bounded check, structural handle, diagnostic report or successful test as a general proof. The ledger is the durable engineering record.

## Fresh conversations and handoff

Use [handover.md](handover.md) for scoped history retrieval and recovery.
Keep the short changing checkpoint separate from these standing instructions.
Record the verified head, next objective, semantic changes, validation results,
blockers, changed decisions and snapshot mismatches. Resume an interrupted
publication by inspecting the remote branch first. If the intended commit
already landed, verify it instead of creating a duplicate.

Gessoskill maintenance is unnumbered on its own main branch. It uses the
same expected-parent, scope, review and remote verification safeguards.
A request for discussion alone does not authorize a repository write.
