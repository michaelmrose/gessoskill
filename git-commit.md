# Git commit messages and numbered revisions

A diff shows what changed; a useful commit message explains why the change
exists and what it establishes. Preserve readable history across Gesso,
HumanHelp and related projects. [revision-workflow.md](revision-workflow.md)
owns package construction and installer behavior; [workflow.md](workflow.md)
owns development and delivery state.

## 1. General conventions

Use an imperative subject, capitalized and without a final period.
Aim for about 50 characters when practical; treat clarity and an exact
required revision suffix as more important than a hard character limit.
Separate subject and body with a blank line and wrap prose at about 72
characters. Explain what and why rather than narrating every changed line.

The subject should complete the sentence "If applied, this commit will ...".
For example, "Preserve command outcome identity" is preferable to
"Preserved command outcome identity".

A commit should be bounded and coherent. Do not hide unrelated changes
behind a generic subject or replace a meaningful message with an installer
boilerplate. Include applicable issue references only when known.

## 2. Numbered full-file revisions

Use the exact allocated revision as the final parenthesized suffix of
the subject: `(v<N>)`. Do not copy an example number into a real delivery.

Illustration:

```text
Preserve command outcome identity (v9001)

Keep logical command identity across transport attempts so that
reconciliation cannot treat a missing response as rejection.

Add the exact regression coverage and record the residual obligations
in the relevant follow-up revision.
```

The actual body must describe the actual change. Do not claim that tests
were added or ran unless they did. If tests are in another revision,
describe the dependency rather than implying they are part of this commit.

The inspected November 5 Python installer appends the correct revision
suffix to a subject that lacks a recognized terminal suffix; it rejects
a recognized terminal suffix with a different revision. It preserves an
already matching suffix. Supply the correct suffix yourself so the
packaged and committed messages agree, and validate it before delivering.

One numbered delivery represents one complete destination file.
A corresponding message must not claim a whole multi-file project has
been completed if this file establishes only one part. Do not imply
installation or push merely from generation of a commit-message file.

## 3. Evidence-aware messages

For semantic, proof, testing and qualification work, make the material
scope recoverable from the message:

- Identify the actual behavior, proposition, boundary or dependency changed.
- Record important assumptions, preserved invariants or failure modes.
- Report actual checks concisely when useful; identify relevant subject
  and outcome rather than a bare "tests passed".
- Distinguish local diagnostics, finite exploration, external proof checks,
  hosted execution and native qualification. Name the residual blocker
  when it affects the meaning of the commit.

An honest limited result is more useful than claiming a new assurance
milestone without supporting evidence. Do not claim a duty discharged
unless the applicable requirements and correspondence establish it.

## 4. Non-numbered maintenance and Gessoskill

Authorized direct maintenance commits and Gessoskill documentation commits
need not consume Gesso's implementation revision sequence. Use normal
imperative subjects and explain the scope. Update the modernization ledger
where applicable. A direct commit is not an implicit authorization for
future direct Gesso implementation writes.

Do not invent a revision suffix for an unnumbered change, amend prior
history to retrofit numbering, or force-push to bypass a conflict.

The original Org-formatted commit advice has been preserved in substance.
The numbered-delivery details are based on the same inspected installer
described in revision-workflow.md. Current maintainer instructions and
verified tooling govern if they differ.
