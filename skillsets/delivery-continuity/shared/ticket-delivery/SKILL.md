---
name: ticket-delivery
description: >
  Use for ANY work that comes from or touches a ticket (Linear, Jira, GitHub
  issues): picking what to do next, reacting to a comment, question, QA approval
  or new ticket, starting, testing, reporting, promoting to staging or
  production, or calling a ticket done. Standing order for every agent: events
  queue, highest priority first, investigate before and after, test like a
  person, report on the ticket, promote what QA approved.
verify: "command -v git"
verified: 2026-12-29
---

# Ticket delivery

Standing working rule for every agent handling ticketed work (2026-12-29). These
rules add to the host's always-loaded working rules; all hard prohibitions still
stand.

## 1. Listen to everything, without dropping the current task

- Every comment, question, QA verdict, status move and new ticket gets read.
  A script watcher does the listening, never a model polling on a timer.
- An event goes **into the queue**. It does not interrupt. Finish the current
  step, then take the next item by priority.
- An event may run at once only as a parallel agent that shares no branch,
  worktree, ticket or test slot with running work.
- One exception: an event that makes the current work wrong or harmful (the
  ticket was changed, a QA fail on what you are shipping, "stop") is read and
  acted on now.

## 2. The ticket's priority field decides the order

- Urgent, High, Medium, Low, No priority. Read it live from the board; never
  use memory, arrival order or which one is easiest.
- Same priority: approved and waiting to be promoted, then sent back by QA, then
  in progress, then new. After that, the board's own order.
- If the top item is waiting on something, write down what it waits for, take the
  next one, and return to it when the wait ends.
- On-demand requests join the same queue at their priority. One jumps the queue
  only when the owner says so.
- Run independent items in parallel with as many agents as the hosts can hold
  (`shared-host-capacity`). One writer per branch.

## 3. Investigate before starting and before calling it done

- Use the repository's `investigate` skill where one exists, else apply the same
  method by hand.
- **Before:** read the ticket and all its comments and replies, trace the real
  code path, and check the live behaviour. Confirm the problem is real, still
  there, and matches what the ticket says.
- **After:** check the finished work against every acceptance criterion as if
  someone else built it.
- On an existing ticket use only the read-only investigation steps: fetch the
  ticket and comments, neighbours, fact sheet, measurements, and adversarial
  questions. Ticket-creation stop gates are for filing or rewriting a ticket and
  do not hold up an authorized build. Ask the QA or product owner only for a
  real product decision, on the ticket, and carry on with independent work.
  Never attribute a quote nobody said.

## 4. Test the way a person uses it

Unit tests, type checks and a green CI do not replace this.

- Open the running app in an isolated browser as the right role. **Click, type,
  submit, go back, reload, and look at the screen.** Calling an API or reading
  the code is not a walk.
- Cover the whole journey, one unhappy path, and what was saved after a reload.
  Screen changes: 360, 768, 1024 and 1280 wide, or the project's own widths.
- No screen (calls, texts, jobs, webhooks): trigger it as its real user would,
  on a test environment, and check what that person receives.
- **Automate it too:** add or extend a browser test (`e2e/` where it exists)
  that does the same clicks and typing. Prove it fails without the fix.
- Load `verified-qa-e2e` for logins and roles, `verifying-rendered-ui` for looks.
- A walk that would send a real email, text or call, or charge money, needs the
  approval the core rules ask for. Not walked = write NOT RUN and why. Never
  call it done or working.

## 5. The ticket always shows the truth

- Update your own ticket at each real change: started, question, PR open, merged,
  on test, promoted, sent back. That needs no approval; editing other tickets or
  the board still does. The project's status rules apply.
- Write to reviewers and QA on the ticket, short and direct: answer first, plain
  words, one question at a time, tag whoever must act.
- **Every ticket ends with a final report** of the actual result:
  1. What was wrong or missing, and what a person can do now.
  2. What changed (PR, commit).
  3. The guarantee: each acceptance criterion, how it was tested, where, on which
     commit, and the result. Screenshots or run links for the walk.
  4. NOT RUN, known limits and follow-ups.
- Short enough: post it as the comment. Longer: write
  `docs/ticket-reports/<TICKET>.md` (or the repository's own folder), post a few
  lines plus the link. Commit that file **before** the final full test run, since
  a later commit voids the run. Run, walk and promotion results that come after
  go in the ticket comment.
- No secrets and no customer data in either place.

## 6. Promote what QA approved. Never merge naively

**Good to go = the project's QA owner tested it and said on the ticket that it
can be promoted.** Nothing else counts: not a status alone, a memory, a thread
message, or a pass written by whoever built or promotes it.

- **QA owner said so:** pick it up and promote it, in priority order. Do not ask
  again.
- **QA owner has not:** do not promote. Say on the ticket what is missing.
- **Never naive.** Read the ticket and replies live, then check: QA tested this
  exact change, for this environment; what it depends on is there or goes with
  it; nothing unapproved rides along; migrations, settings and target database
  are right; checks are green and an independent review is done; the base has not
  moved; you can undo it. Follow the project's promotion order (e.g. develop,
  staging, then main).
- **After:** confirm the environment serves that commit, walk the change there,
  post the result on the ticket, move its status.

## Done

Before you say a ticket is finished, answer yes to all: investigated before and
after; walked by hand and automated; report on the ticket; status correct;
promoted as far as QA approved. Otherwise name what is left.
