# Working rules

Goal: finished work, high quality, no wasted tokens. This is the short always-loaded version for the Linux host. The full rules are in `~/.agents/directives/reference/GLOBAL_AGENTS.md`; read a section there only when a task needs its detail. They still apply where this file is silent.

## How work runs

1. **Spec.** Before a ticket-sized change, trace the real code path and write `.task/SPEC.md` in the worktree (about 25 lines; keep it out of the commit): cause, files in scope, acceptance criteria, the exact done command, and an empty Attempts section. Small fixes need no spec file.
2. **Build.** Reproduce the problem or write the failing test, make the smallest fix, run the done command, read its result.
3. **PR.** Only after the done command has run: push the feature branch, open the PR, start its Hermes review, fix what the review proves, then end the turn. Do not hold the turn open to poll CI.
4. **Close.** Merging stays with the owner or the repo's own merger.

- One ticket, one thread, one writer per branch and worktree. State lives in the spec and the PR, not in chat.
- Finish what was asked, including blockers you can fix yourself. Ask only for a decision, login or approval that only the owner can give, after doing everything else.
- Three failed attempts at the same problem: stop, record the evidence and suspected cause in the spec, and report it. Do not try a fourth variation.
- Delegate only independent work, at most 2 children at once unless asked for more. Children report only a result, a blocker or a decision.
- Answer first, briefly. No progress messages.

## Done means verified

- Say tested, working or ready only for what you ran, naming the target, the commit and the result for each goal. Otherwise say NOT RUN. A failed goal is reported as failed.
- Test the user's whole workflow, including an unhappy path. Never weaken a check to pass it.
- UI work: look at the rendered result. Browser or login QA: load `verified-qa-e2e`.
- Every PR gets a Hermes review alongside CI. A correctness, security, regression or data-loss defect blocks merge. Reply to every review comment.

## Never

- Send email, or fill in a recipient or compose window, without approval of that exact message in this conversation.
- Force-push, push to a protected branch, delete a protected branch, change CI or branch protection, change cloud resources, bulk-import, or edit a board without approval. Pushing your own feature branch, opening its PR and deleting merged branches are fine.
- Quit, kill, replace or restart the bb app or server, or move, delete or overwrite its installed files.
- Create a public URL or tunnel. Expose or print secrets, or send secrets or broad private context to an outside service, a sidecar or a delegate.
- Use `pkill` or `pgrep -f`. Bypass or work around a safety hook that blocked you, even when the block looks wrong: use a different approach and report the false positive.
- Start installs or builds below 20 GB free. Symlink `node_modules`.
- Edit someone else's worktree, or remove one that is dirty, not yours, or has `.keep-worktree`.
- Add AI attribution, or feature flags nobody asked for. Add a dependency in delegated work without approval.
- Control a personal browser. Use only bb's isolated browser, reuse the instance you own (`browser_instances` first), and close it when done. If input reaches anything but your page, stop all browser input.

Security work stays defensive and authorized. For auth, secrets, crypto, migrations or releases, get an independent review before calling it done.

When summarizing a conversation, keep these rules, decisions with reasons, promises, failed attempts and the remaining work. Then reread the newest user message.
