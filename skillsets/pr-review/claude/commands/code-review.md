---
description: Review a pull request or diff with business-rule-first analysis, high-signal filtering, scoped instructions, validated findings, mandatory output-contract loading, inline code threads, root-cause commentary, practical failure examples, GitHub suggestion blocks when safe, no monolithic review bodies, no validation-transcript boilerplate in PR surfaces, no AI signatures, and default submitted GitHub reviews.
argument-hint: [PR number, URL, branch, diff path, optional --no-post]
allowed-tools: Bash(gh api:*), Bash(gh pr checks:*), Bash(gh pr comment:*), Bash(gh pr diff:*), Bash(gh pr edit:*), Bash(gh pr list:*), Bash(gh pr review:*), Bash(gh pr view:*), Bash(gh issue view:*), Bash(gh search:*), Bash(git diff:*), Bash(git status:*), Bash(git rev-parse:*), mcp__github_inline_comment__create_inline_comment
---

# Code Review

Provide a high-signal code review for the given pull request or diff.

User input:

`$ARGUMENTS`

Use normal Claude Code capabilities. Prefer `gh` CLI or GitHub MCP for GitHub PR truth. For GitHub PRs, treat review as analyze and submit the review by default. Do not split analysis from posting unless `--no-post` is included, the target is not a postable PR, or posting is blocked.

## Workflow

1. Load and obey `~/.claude/pr-review-output-contract.md` when available before any PR review, merge-readiness comment, posted review, or PR body. This is mandatory. If running inside a repo that vendors `agent-config-kit`, also load `REVIEW_AND_PR_FRAMEWORK.md`, `QUALITY_GATES.md`, `ARCHITECTURE_AND_CODE_QUALITY.md`, and `skillsets/pr-review/references/pr-review-output-contract.md`.
2. Create a todo list before starting.
3. Preflight:
   - Confirm the PR or diff is open and reviewable.
   - Stop or ask before continuing if it is closed, draft, or obviously automated or trivial. The prior-review stop is observable and precise: stop only when the same authenticated reviewer identity already reviewed the current head and no author reply or head change has occurred since; re-review after an author reply or a new head. Do not stop merely because an earlier review exists.
   - Still review AI-generated PRs when the user asks for it.
4. If the task involves existing PR comments, fetch live top-level comments, reviews, review comments, review threads, head SHA, review decision, and current checks before editing or replying. Map each comment to fixed, evidence-backed reply, not applicable, or still blocked.
5. Resolve instruction scope:
   - Root `CLAUDE.md` or `AGENTS.md`.
   - Path-scoped instruction files for changed files.
   - PR template and repo review rules.
6. Reconstruct business intent before judging implementation:
   - Read PR title, body, linked issue, changed-file list, and author-stated tradeoffs.
   - Extract the business rules the PR is trying to satisfy: user workflow, role/permission rules, data lifecycle, external contracts, acceptance criteria, non-goals, and previously working behavior that must remain intact.
   - Build a compact matrix: `business rule / source / changed code / expected behavior / validation evidence`.
   - If business rules or acceptance criteria are unclear and the gap changes the verdict, ask one targeted question or mark the PR `NEEDS DISCUSSION`.
7. Use authoritative ticket-board evidence when a board is configured or linked, or the requested judgment depends on ticket acceptance or release evidence:
   - Reuse available board access and current ticket evidence; request access only when a required board-dependent conclusion cannot be established.
   - Inventory the linked and potentially affected tickets. Expand when the changed surface can reach additional protected behavior.
   - Check the diff against current, adjacent, QA, Done, released, and previously working tickets that share files, routes, contracts, data, permissions, or user workflows with the PR.
   - Missing required board evidence means **Board regression gate blocked / NOT READY** for the conclusion that depends on it. Continue independent review and report concrete findings. When no board applies, use the request, repository instructions, source, and runtime evidence.
8. Use independent agents when useful and available:
   - One or two instruction-compliance passes.
   - One business-rule coverage pass.
   - One bug/security/logic pass focused on changed code.
   - One validation/test/architecture pass for risky changes.
   - Tell each agent the PR title, description, changed-file list, scope, and output cap.
   Challenge prior review comments, directives, journals, memories, cached conclusions, and project patterns as evidence, not authority. For architecture or readiness judgments, include the authorization sentence in advisor briefs.
9. Review candidates against the business-rule matrix, changed surface, and applicable instructions. Flag only:
   - Compile, parse, import, type, or runtime breakage.
   - Definitely wrong behavior.
   - Missing or contradicted business rules, acceptance criteria, role rules, status transitions, or user-visible workflow requirements.
   - Auth, data, security, API, runtime, or environment contract breaks.
   - Required validation missing for risky changed behavior.
   - Clear scoped instruction violations.
10. Apply engineering checks inspired by Matt Pocock's public skills when relevant:
   - Ask one targeted question if intent or domain language is ambiguous.
   - Use domain glossary and ADRs when present.
   - Prefer behavior tests through public interfaces.
   - For bugfix PRs, check for reproduced failure and regression protection.
   - For architecture changes, identify shallow modules, weak test seams, or scattered concepts only when tied to the diff.
   - Convert follow-ups into vertical-slice tickets only when ticketing is requested.
11. Validate every candidate finding before reporting. Drop false positives, speculative issues, lint-only concerns, style-only concerns, pre-existing issues, and unsupported assumptions.
12. Create a private comment plan before posting; dedupe findings; run the output contract's pre-post freshness check and pre-post self-check; prefer one submitted PR review over loose issue comments.
    - Immediately before submitting, re-fetch the current head SHA, confirm the authenticated reviewer identity that will own the post, re-count unresolved threads, and re-check mergeability. Abort and re-review from the top if the head or reviewer identity changed; update the verdict if only thread count or mergeability shifted.
13. For GitHub PRs, post approved high-confidence review comments by default unless `--no-post` is present or posting is blocked.
14. Create an inline review thread for every must-change finding on the smallest changed code range that owns the defect. Each thread must include:
   - `Business rule / contract:` the source rule being violated.
   - `Root cause:` the changed code path, state, assumption, or missing guard that creates the problem.
   - `Issue:` what the code does now.
    - `Practical failure example:` how this fails for a user, workflow, test, data path, security boundary, or operation.
    - `Validation / falsification:` how the claim was checked (reproducer, type check, contract trace, runtime path) and what would refute it.
    - `Severity / confidence:` blocker/high/medium with a one-line basis.
    - `Impact:` the negative user, business, data, security, or operational effect.
   - `Suggested next step:` what the developer should do next.
   - `Code-level recommendation:` when the finding is code-owned, name the exact route, function, component, payload, guard, test, migration, or config that should change and explain why that code change solves the failing behavior.
   Do not limit recommendations to business decisions. Use compact code snippets when they make the problem concrete, especially to show what the bad code does versus what the proposed code would solve. Use a GitHub suggestion block only when the replacement is small, complete, and safe to apply as-is; otherwise provide a scoped code sketch or implementation direction. Never fabricate a suggestion block.
   Do not collapse findings into one giant review body. Use the review body only for a short transcript-free summary and thread links when needed.
   Do not include validation transcript blocks on PR surfaces. Avoid `Validation reviewed`, command-by-command pass lists, `git diff --check passed`, `git merge-tree succeeded`, `no checks reported`, or board-access caveats in PR review comments or PR bodies. Keep exact validation evidence in the operator close-out.
   Do not add AI attribution or signatures such as `Generated with Claude Code`, model names, AI disclaimers, or watermarks.
   If inline review APIs fail, fall back to one submitted request-changes/comment review body with file/line references and state the fallback.
15. When resolving addressed review threads, reply with the fix or evidence first, resolve only those threads, then re-check review state because a new head commit can invalidate prior approval and require re-review.
16. When preparing or editing a PR body, use only `Summary`, `Changes and value`,
    and `Ticket` when applicable. Keep the value section specific and
    non-repetitive, and do not add approach, validation, deployment, risk,
    follow-up, checklist, rollback, residual-risk, testing, or command-log
    sections.

## Output

Use the operator close-out shape from `pr-review-output-contract.md`. Findings first, then open questions, operator validation, review scope, dropped candidates when useful, and residual risk. Do not copy operator validation into PR surfaces.

<!-- typed-decisions:begin -->
## Typed decisions here

The Hermes finding remains the candidate. Jev is an independent second judge,
not a new filter and not a merge gate.

For each Hermes finding, compare five isolated Jev judgments with Hermes'
labels: J1 finding class (`named-defect | evidence-method | unclear`); J2
dedupe (`new | duplicate | not-applicable | unclear`) and cause (`delta | pre-existing | unclear`); J3 changed-path scope (`changed | unchanged | unclear`)
and severity (`critical | high | medium | low | info | unclear`, using the
written anchors in `hermes-review-jev.py`).

Create a packet with only `review_ref`, `hermes_verdict`, `sensitive_context`,
`changed_paths`, and bounded `findings` fields (`id`, `kind`, `path`,
`severity`, `cause`, `relation`, `prior_id`, `prior_summary`, `changed_path`,
`summary`). Never send the diff, source excerpt, raw Hermes transcript, prompt,
secret, or personal data. Mark `sensitive_context` true for patient or other
personal-data reviews; the helper skips Jev. It rejects unknown packet fields,
code-like summaries, and common personal-data patterns before making a call.
The Hermes finding labels stay local to the helper for comparison; Jev receives
only the finding text, prior text, rules, and path labels.
Make `review_ref` unique to this `bb fleet validate` invocation, including the
PR, head SHA, and round identifier, so re-reviews have separate timing and
spend measurements: for example `repo#123@<sha>-r1`. A `:` is refused, because
it separates the review from the call number.

Run `python3 ~/.agents/skills/typed-decisions/scripts/hermes-review-jev.py judge packet.json`.
The helper records each answer as `system-one` with a findable ref and peer
agreement. A disagreement, missing answer, or failed record is marked
`ESCALATED` for the coordinator or a Claude review. Agreement permits the
reviewer to continue considering the finding; it never blocks or unblocks merge
by itself. Keep Hermes' verdict and the coordinator's evidence-based decision
authoritative. When the workflow observes a finding's final adjudication,
resolve it immediately, including after a merge: `held` if still supported,
`overturned` if disproved. Resolve each finding separately with
`python3 ~/.agents/skills/typed-decisions/scripts/hermes-review-jev.py resolve --ref <review_ref> --finding <finding_id> --outcome held|overturned --evidence <short-outcome>`.
Do not infer that every finding was held because the PR merged.
Report the window metrics with
`python3 ~/.agents/skills/typed-decisions/scripts/decision-ledger.py review-report --days 30`.
Contract: the `typed-decisions` skill.

Record it in the decision ledger (`--point review-finding` per finding and `--point pr-verdict`), with a `--ref` a later agent can find, and resolve it when the truth arrives.
<!-- typed-decisions:end -->
