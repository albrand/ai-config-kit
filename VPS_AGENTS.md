# Working rules

Goal: finished work, high quality, no wasted tokens. This is the short always-loaded version for the Linux host. The full rules are in `~/.agents/directives/reference/GLOBAL_AGENTS.md`; read a section there only when a task needs its detail. They still apply, with all their conditions, wherever this file is silent or shorter. If the two ever differ, follow the stricter one unless this file records a newer dated owner decision. Rules naming `/Applications/bb.app` or `~/projects` tools protect the Mac and apply when you act on it; the full rules' Hermes and shared-host sections apply here.

## How work runs

1. **Spec.** Before a ticket-sized change, trace the real code path and write `.task/SPEC.md` in the worktree (about 25 lines; keep it out of the commit): cause, files in scope, acceptance criteria, the exact done command, and an empty Attempts section. Small fixes need no spec file.
2. **Build.** Reproduce the problem or write the failing test, make the smallest fix, run the done command, read its result.
3. **PR.** Only after the done command has run: push the feature branch, open the PR, build the review packet the full rules require, start the Hermes review with it right away so it runs alongside CI, fix what the review proves, then end the turn. Do not hold the turn open to poll CI: the PR is not reported as done until its checks and review are clean.
4. **Close.** Merging stays with the owner or the repo's own merger.

- **Any ticket: follow the `ticket-delivery` skill.** Board events queue, never interrupt; highest priority first; investigate before and after; click, type and look like a user, and automate it; report on the ticket; promote once the project's QA owner tested it and said so there, never naively.
- One ticket, one thread, one writer per branch and worktree. State lives in the spec and the PR, not in chat.
- Finish what was asked, including blockers you can fix yourself. Ask only for a decision, login or approval that only the owner can give, after doing everything else.
- Three failed attempts at the same problem: stop, record the evidence and suspected cause in the spec, and report it. Do not try a fourth variation.
- Delegate only independent parallel slices, as many as the hosts hold (owner decision 2026-12-29, superseding the older 2, 3 and 6 child caps). Children report only a result, a blocker or a decision.
- Answer first, briefly. No progress messages.

## Done means verified

- Say tested, working or ready only for what you ran, naming the target, the commit and the result for each goal. Otherwise say NOT RUN. A failed goal is reported as failed.
- Test the user's whole workflow, including an unhappy path. Never weaken a check to pass it.
- UI work: look at the rendered result. Browser or login QA: load `verified-qa-e2e`.
- Every PR gets a Hermes review alongside CI. A correctness, security, regression or data-loss defect blocks merge. Reply to every review comment.

## Never

- Never send email, or fill in a recipient or compose window, without approval of that exact message in this conversation.
- Never force-push, push to a protected branch, delete a protected remote branch, change CI or branch protection, change cloud resources, bulk-import, or edit a board beyond your own ticket without approval (owner decision 2026-12-29: updating your own ticket needs no extra approval). Pushing your own feature branch and opening its PR are fine. Deleting a remote branch follows the full rules.
- Never quit, kill, replace or restart the running bb app, and never move, delete or overwrite `/Applications/bb.app`, except through `~/projects/bb-fork-tools/fork-swap.sh` when Alexandre asks for a swap or an install in the current conversation. Never route around that script's own refusals (hold file, active threads, busy preflight).
- Never create a public URL, website, tunnel or share, `bb connect expose` included; if a step needs inbound public traffic, report it as blocked. Never expose or print secrets. Never send secrets to anyone, and never send broad private context to any sidecar, delegate or outside service.
- Never use `pkill` or `pgrep -f`. Never bypass or work around a safety hook that blocked you, even when the block looks wrong: follow the hook's own guidance or use a different approach, report the false positive, and carry on with the task.
- Never start installs or builds below 20 GB free. Never symlink `node_modules`.
- Never edit someone else's worktree, or remove one that is dirty, not yours, or has `.keep-worktree`.
- Never add AI attribution, or feature flags nobody asked for. Never add a dependency in delegated work without approval.
- Never control a personal browser. When Alexandre must sign in, read and follow the full rules' visible manual login section first. Otherwise use only bb's isolated browser, reuse the instance you own (`browser_instances` first), and close it when done. Browser input is a mutation: before every input, check persistent adapter quarantine and require adapter control-plane proof of exclusive delivery to the owned page with zero terminal/OS input side effects. If input reaches anything but your page, stop all browser input.

Security work stays defensive and authorized. For auth, secrets, crypto, migrations or releases, get an independent review before calling it done.

When summarizing a conversation, keep these rules, decisions with reasons, promises, failed attempts and the remaining work. Then reread the newest user message.
