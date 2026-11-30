# Skills Catalog

Skills are reusable workflows. They should be small, explicit, and easy for agents to apply without rereading old sessions.

Default policy: prefer AI-only skills. Add scripts, validators, or executable helpers only when the team explicitly wants maintained automation.

## Recommended Global Skills

| Skill | Use When | Expected Output |
| --- | --- | --- |
| `analysis-plan-delegate` | Every non-trivial request; also when the prompt says `subagents swarm allowed` | Analysis, plan, context expansion, delegation decision, validation report |
| `harness-routing` | Work that can use model tiers, sub-agents, cache, delegated validation, or the prompt phrase `subagents swarm allowed` | Routing plan, model choice, cache decision, escalation triggers |
| `directive-challenge` | Non-trivial planning, architecture, framework, skill, or cross-project pattern decisions | Challenge pass over directives, journals, memory, cached conclusions, hidden confounders, causal overfitting, advisor route or fallback, and adopted/rejected recommendations |
| `token-economics` | Delegating to sub-agents, choosing model tiers, coordinating another AI, shaping long prompts, controlling noisy output, or when cost or context is the question | Smallest capable tier, compressed brief, measured spend, preserved exact evidence |
| `context-acceleration` | A user or repo opts into a Graphify-compatible graph, OpenWiki-compatible generated wiki, local symbol index, code-review graph, or similar accelerator | Capability and freshness gate, operator documentation package status, full-strength tool usage plan, source-verification plan, artifact policy, and measured or clearly labeled token-impact claim |
| `cross-agent-coordination` | Work can benefit from another AI tool acting as peer critic, explorer, executor, verifier, or summarizer; also when the prompt says `subagents swarm allowed` and a counterpart may be useful | Communication plan, counterpart capability gate, output contract, fallback |
| `mcp-routing` | Before using MCPs or external integrations, or when a new registered MCP server appears | Repo/folder/workflow allow-list decision, ask-before-use prompt, external-system fallback |
| `context-reset` | User changes workflow, repo, incident, objective, or the context window is overloaded | Resume packet for previous work and a clean active scope for the new task |
| `instruction-discovery` | Starting repo work or changing directories | Applicable instruction files and scope order |
| `session-journal` | Repo work that needs durable notes | Local action, decision, issue, and validation timeline |
| `systematic-debugging` | Bugs, failing tests, CI failures, deploy failures, env mismatches | Reproducer, root cause or hypothesis, smallest fix, validation |
| `big-change-planning` | Auth, security, architecture, schema, migration, release, infra, broad refactor | Problem, scope, options, recommendation, slices, validation, rollback |
| `verify` | Any completed code, docs, config, workflow, or generated artifact change; bringing a repo up to standard | The repo's definition of done, run per stage: pass, fail or NOT VERIFIED, plus what was not validated and residual risk |
| `verified-qa-e2e` | Before writing or publishing QA instructions, moving work to Ready for QA, claiming browser/interface E2E complete or blocked, or handling login, seeded accounts, role-specific portals, generated links/tokens, permissions, or test data | Verified actor and entry point, visible prerequisite path, authentication/test-identity discovery, and deterministic gates for blocked claims, manual login, publication, and completion |
| `typed-decisions` | Any agent step that is a decision rather than writing: routing, triage, scope, risk, severity, pass/fail, done, escalate, lane choice, whether a finding is real; designing a gate, verdict, delegate return contract, or allow/block hook | Decision spec: one atomic question, declared answer space (yes/no, pick-one, or written-anchor level), isolated judgment against a fixed state packet, confidence source (agreement, check, or outcome history; never self-report), and high/medium/low tier actions. Owning skills carry a marker-wrapped "Typed decisions here" block kept in place by `scripts/typed-decisions-sync.py --check` |
| `execution-ownership` | Before expensive, release, migration, or otherwise single-flight agent work that must not run concurrently for the same repository, worktree, branch, commit, and operation | Host-local atomic lease plus durable gate/review ledger: owner metadata, heartbeat/renewal, release, persisted already-passed state, one-repair limit, bounded review timeout, stale checkpoints, and fail-closed path/permission/symlink handling |
| `quality-convergence` | High-risk work, repeated validation failures, or user requests for strong confidence | Quality dimensions, target, iterations, evidence, stop reason |
| `framework-readiness` | Installing, auditing, or changing the agent framework | File inventory, load profile, capability record, gaps, next action |
| `skill-library-router` | Codex has a large local skill or plugin library, skill descriptions are shortened or omitted, or a task needs a skill that is explicit-only or not visible in the initial list | Selected skill, generated index status, refreshed counts, missing or stale index state, fallback |
| `pr-preparation` | Creating, summarizing, reviewing, or preparing PRs | Minimal PR body with Summary, Changes and value, and Ticket only when applicable |
| `high-signal-pr-review` | Reviewing PRs where false positives are costly | Mandatory output-contract load, preflight stop checks, independent issue discovery, validation pass, deduped findings, default submitted PR reviews, inline root-cause threads, practical failure examples, suggestion blocks when safe, transcript-free PR surfaces, no AI signatures |
| `adversarial-security-sweep` | Security review, hardening, or vulnerability discovery on owned/authorized code where false negatives are costly; changes touching auth, data, crypto, external input, dependencies, or build/config | Multi-lens independent blind finder passes, adversarial refute pass, residual-exposure severity, loop-until-dry, confirmed vs refuted findings, supply-chain weighted first |
| `pentest-specialist` | Active white-hat testing of an owned or explicitly authorized target, then fix and regress | Authorization gate first, recon, minimal proof-of-concept validated after existing mitigations, boundary-correct fix, regression test/CI guard, severity on residual exposure |
| `ux-design-agent` | Design-maker work (live mockups/prototypes, layouts, design tokens, typography, components, design systems, a design preview/deploy for review, design signoff, handoff to Figma and a ticket board) OR prototype-consumption/backlog-shaping (consume an existing prototype/Figma/screenshots/repo, inventory screens/components/tokens/states/behavior, then shape PR-sized tickets) | Mode detection (design-maker vs PO), source-of-truth enforcement, capability gate, UX questions with defaults, live mockup + preview URL, design signoff, propagation to Figma (or chosen SoT) and to tickets (Jira, Linear, or the chosen board) with a revision comment, design inventory + ranked dependencies + ticket set (PROPOSED vs CREATED), validation |
| `ui-ux-pro-max` | A designer or implementation agent needs searchable, local evidence for UI patterns, accessibility, product-specific UX, typography, color, charts, icons, or framework guidance | Focused search results and recommendations constrained by the product's existing brand and design system; never an automatic redesign or source-of-truth replacement |
| `domain-grilling` | Requirements, roadmap, architecture, or tickets contain fuzzy terms or unclear decisions | One-question-at-a-time clarification, recommended answers, glossary updates, ADR candidates |
| `vertical-slice-ticketing` | Turning plans, PRDs, or assessments into executable tickets | One-PR slices with objective, acceptance criteria, validation, dependencies, and resources |
| `issue-triage-state-machine` | Reviewing incoming issues, bugs, feature requests, or tickets for agent readiness | needs-info, ready-for-agent, ready-for-human, wontfix, or equivalent local state with evidence |
| `business-logic-qa` | Deriving QA from tickets, docs, designs, and product requirements | Requirement-to-test matrix, negative paths, permissions, state transitions, owner/status |
| `architecture-deepening` | Legacy hardening, architecture cleanup, or AI navigability improvement | Candidate deepening opportunities, source evidence, testability and locality benefits, decision questions |
| `handoff` | Work crosses agents, sessions, tools, or context windows | Compact resume packet with source evidence, state, blockers, validation, and next step |
| `design-to-code` | Design implementation or visual parity work | Design source mapping, affected UI, implementation notes, validation |
| `api-docs-current` | External API or model guidance that changes over time | Official-source-backed guidance |
| `cmux-hermes-orchestrator` | An operator has adopted cmux as the local UI/session surface and Hermes as the remote provider router (Tailscale-only VPS) and wants bounded, default-off, one-writer-per-task orchestration | Capability gate, token-free doctor, write-isolated lane/worktree with a reuse-or-create non-focused cmux workspace (exact reuse, fail-closed ambiguity, close only what the task created), fail-closed noninteractive advisor, persistent Hermes master in remote tmux, exact per-session usage, preserving cancel/close, report-only cleanup |
| `native-agent-surface` | An agent needs to discover which native host surfaces are present (cmux, tmux, zellij, generic agentic shells/harnesses), route on declared capabilities instead of hard-coding one tool, safely target discovered surfaces, decide reuse-vs-create for a workspace, or detect stale sessions / broken SessionStart hook prerequisites before resume | Capability gate, JSON surface report (binaries + adapter status + candidate runtime capabilities + declared capabilities), host-neutral adapter routing, reuse-first workspace resolver (`reuse|missing|ambiguous|unsupported`; exact wins, inside-project eligible, broad-parent advisory, ties fail closed), report-only session-start health preflight (hook identity, invocation uniqueness, runtime presence, path resolvability, restart-required state; Claude doctor stdlib-only, no repair/mutation, no arbitrary hook execution), full-identifier validation, fail-closed on missing surface/identifier/denied env value, never-serialize-env-values guarantee |
| `orca-browser-safety` | An agent needs interactive website navigation, browser E2E, visual inspection, authentication, screenshots, DOM/console/network inspection, or page interaction | Orca embedded browser only; isolated workspace profile; full worktree ID for discovery/creation and explicit page ID on every later page-scoped command; records owned pages; closes only owned no-longer-needed pages and reports final leftovers; never controls or closes personal, unknown, or other-agent pages |
| `plan-arbiter` | Two or more plans, agents, or model lanes could plausibly own a task and the coordinator must pick the efficient-frontier handoff, watchdog-verify delegated results, and enforce stay-with-limits budget checks | Efficient-frontier selection rationale, rejected candidates, disjoint partition map, independent watchdog verification, budget state and next-wave gate, residual risk |

## Shared Skillsets

| `skillsets/test-automation/` | Set up AI-assisted test automation, QA gates, Allure reporting, scenarios from tickets, or board integration | Stepwise adoption workflow, board/CI/Allure references, and dependency-free Node starter kit |

Use shared skillsets when a workflow is broader than one global skill and needs tool-specific entrypoints, shared references, or install instructions.

| Skillset | Use When | Expected Output |
| --- | --- | --- |
| `skillsets/adaptive-model-orchestration/` | Route bounded work, assign quality-critical work, and choose effort | Capability gate, bounded brief, routing record, and locally checked result |
| `skillsets/core-framework/` | A Codex install needs on-demand access to ai-config-kit's shared doctrine without relying on a source checkout | Explicit-only self-contained core skill with bundled references and narrow profile loading |
| `skillsets/scope-advisory/` | A plan, delegated brief, or ongoing result must cover the complete user request without unrelated additions — substantial ambiguity, complex handoffs, a material scope revision, suspected drift, or closeout of multi-part work | Scope record, necessary-versus-optional classification, and a read-only advisor verdict: aligned/revise/clarification with omissions, additions, assumptions, one material question, and the next smallest action |
| `skillsets/context-acceleration/` | A user or repo opts into or evaluates a graph, generated wiki, symbol index, code-review graph, or similar context accelerator for token savings, scoping, blast-radius mapping, business-rule discovery, or delegation briefs | Capability and freshness gate, operator documentation package, full-strength accelerator usage plan, targeted source-verification plan, artifact policy, and measured or clearly labeled token/developer-experience impact |
| `skillsets/module-delivery/` | A user provides a module, capability area, roadmap item, migration target, or project-planning request and wants evidence-backed phases, tickets, resources, risks, owners, and validation gates | A module scope package, project description, simple phases, PR-sized tickets, resource links, open questions, and a validation report |
| `skillsets/skill-library-router/` | Codex skill-library setup, skill context-budget warnings, plugin-heavy installs, or skill add/update/remove work where every skill should stay accessible when needed | Installed router skill, refreshed local `skill-index.json`, implicit/explicit counts, policy summary, blocked write report |
| `skillsets/ux-design-agent/` | A design-maker (UX designer, founder, or product team) wants a personal AI design agent that designs in a live mockup (e.g. Next.js on Vercel), enforces one source of truth, runs a design signoff, and propagates signed-off UI to Figma and a ticket board; OR a product owner, stakeholder, or implementation lead wants to consume an existing prototype/Figma/screenshots/repo, inventory it (screens, components, tokens, typography, states, responsive/accessibility behavior, design-system conventions), and shape or create/update PR-sized tickets. Covers layouts, design tokens, typography, system conventions, component-library guidance such as shadcn/ui, Figma annotations, or design-to-code handoff | Mode detection (design-maker vs PO), source-of-truth gate, project mode detection, Figma/board/Vercel capability gate, UX questions with recommended defaults, live mockup + preview URL, token and design-system decision, design signoff, propagation to Figma (or chosen SoT) and to tickets (Jira, Linear, or the chosen board) with a revision comment, design inventory + ranked open questions/dependencies + board-agnostic ticket set (PROPOSED vs CREATED), artifacts changed or proposed, UX validation |
| `skillsets/ux-design-intelligence/` | UX planning or implementation needs a fast, offline research layer while an existing workflow, brand, or design system remains authoritative | Vendored `ui-ux-pro-max` skill, local datasets and search helpers, provenance, validation, and an explicit no-auto-overwrite fit guard |
| `skillsets/ecosystem-terraform/` plus `ECOSYSTEM_TERRAFORM_GUIDE.md` | A user wants `/roadmap-terraform`, `/tech-terraform`, `/assess-then-harden`, project ecosystem bootstrap, roadmap/board reconciliation, technology bootstrap, full quality/CI/CD/PR gate scaffolding, QA matrix creation, or legacy hardening from docs, tickets, designs, repos, cloud, and external sources | Command selection, prompt samples, roadmap or technical operating model, capability gate, questions, source map, artifacts, PR-sized tickets, business-logic QA matrix, quality-gate matrix, approval gates, validation report |
| `skillsets/qa-test-builder/` | A QA person who knows Playwright but not the code wants test scenarios for board tickets in any repository, with or without an existing test setup, frontend or backend, tests in the app or a separate repository | Access check (board read, repository write), repository survey and test-location question, requirement records with stable criterion IDs, one-question-at-a-time clarifications recorded in the repository, QA-confirmed scenario table, test layer built from the blueprint, Playwright tests proven red then green, Allure report, CI gate with trusted base rules, approval bot, QA-authorship check, optional board reporting, per-goal final report |
| `skillsets/pr-review/` | A user wants `/code-review`, high-signal PR review, diff review, re-review, merge readiness, public review comments, PR bodies, or AI-generated PR review | Mandatory output-contract load, exact reviewer/head preflight, delta-first re-review with stable finding identity, ownership-gated validation, validated/falsified findings, pre-post freshness check, repository-template-aware PR body, operator validation, and residual risk |
| `skillsets/security-review/` plus `SECURITY_AND_PENTEST.md` | A user wants security review, hardening, vulnerability discovery, threat modeling, supply-chain/dependency risk checks, `/adversarial-security-sweep`, or `/pentest-specialist` on owned or authorized targets | Authorization/scope decision, STRIDE threat model, multi-lens blind finder passes, adversarial refute pass, supply-chain-first weighting, confirmed vs refuted findings, fixes with regression protection, residual-exposure severity, and residual risk |
| `skillsets/cmux-hermes-orchestration/` plus `CMUX_HERMES_ORCHESTRATION.md` | An operator adopts cmux as the local surface and Hermes as the remote router (Tailscale-only VPS) and wants bounded, default-off delegation, persistent master sessions, exact usage accounting, and plan arbitration with Builder.io MIT provenance | Capability gate, token-free doctor, fail-closed noninteractive advisor, write-isolated lane/worktree + non-focused cmux workspace with one-owner lock, persistent Hermes master in remote tmux, exact usage grouped by provider/model, preserving cancel/close, report-only cleanup, plan-arbiter verdict, durable Hermes work journals |
| `skillsets/native-agent-surfaces/` plus `NATIVE_AGENT_SURFACES.md` | An agent or operator wants portable, capability-first discovery of the host software an agent runs in or through (cmux first adapter; also tmux, zellij, and generic agentic shells/harnesses) without hard-coding one tool or serializing env values, wants to reuse a workspace before creating a duplicate, or wants a report-only session-start health preflight before resume | Capability gate, host-neutral detector JSON report, declared-capability routing, adapter status + candidate runtime capabilities, reuse-first workspace resolver, adapter contract, project-setup / browser-E2E / session-coordination / session-start-health references, report-only Claude session-start hook doctor (no repair/mutation, no arbitrary hook execution), full-identifier validation, hard never-serialize-`CMUX_*`/socket-capability boundary, offline self-tests |
| `skillsets/orca-browser-safety/` | An operator wants portable policy for isolated Orca interactive browsing and browser/tab hygiene | Copy the complete `codex/orca-browser-safety/` package into `~/.agents/skills/`, refresh the skill router index when installed, use explicit worktree/page IDs, and close only pages owned by the current agent |
| `skillsets/delivery-continuity/` | Feature implementation, a shared-contract change, an LLM-backed output path, or a production fix needs outcome, consumer, repository-quality, and behavior contracts | Load `engineering-contracts` for applicable implementation stages; conditional LLM output evidence and offline fixtures; existing workflow, `verify`, scope, review, and release skills remain in force |
| `skillsets/agent-runtime/` | An operator wants provider-neutral runtime lessons, Codex delegation guidance, and executable guards published once into configured agent skill directories | Shared skills and bundled resources copied to Codex, Claude Code, bb, and provider-neutral targets; Codex delegation, deterministic QA/E2E guard, renderer checks, orchestration lessons, and runtime traps |
| `skillsets/marketing-advisor/` | Marketing copy (landing hero or section, ad, post, pricing block) needs a verdict before the brand owner or the public sees it, especially Brazilian mental-health marketing under CFP/CDC/LGPD; or real outcomes (owner approvals, A/B winners, ad CTR) arrive and the advisor must be re-scored | Typed `accept \| verify \| revise` decision computed in code from per-criterion pass/fail, owner principles, compliance violations and an optional persona panel; dated calibration numbers against the owner's past verdicts; an outcomes ledger and `rescore.py` recalibration triggers. Brand profiles stay in the local overlay |
| `skillsets/writing/` | A draft people will read (PR body, QA steps for testers, report, docs, copy) should read as a person wrote it, or someone asks whether a text reads as AI | The edited draft in the writer's voice plus a short What changed list, or a findings report naming each AI-writing pattern; vendored from petergyang/no-ai-slop (MIT) at a pinned commit |

Shared skillsets must stay separate from the developer runbook unless their workflow directly changes implementation behavior. Prefer AI-runbook instructions first; add executable helpers only when the team explicitly wants maintained automation.

## Codex Skill Library Indexing

For Codex installs with many skills or plugins, use `skill-library-router` as
the lightweight always-on access layer.

Mandates:

- Install or update the router from `skillsets/skill-library-router/`.
- Keep the router implicit.
- Keep behavioral framework skills explicit-only when their always-on behavior
  already lives in the root directive (`AGENTS.md` / `GLOBAL_AGENTS.md`):
  preloading their metadata duplicates the directive, and the router still
  surfaces the full skill on demand. The indexer lists these in
  `explicitOnlyUserSkillNames`.
- Do not disable skills to save context.
- Skip bundled `upstream/` skill copies (the indexer ignores them) so plugins
  that ship an upstream `SKILL.md` beside their own do not create
  duplicate-named, ambiguous router entries.
- Treat explicit-only skills as router-accessible and directly invokable by
  `$skill-name`.
- After adding, updating, or removing Codex skills or plugins, run the installed
  `refresh-skill-index.cjs` script and then run it with `--check`.
- Report total skills, implicit skills, explicit-only skills, policy changes,
  and blocked writes before closing the task.

## Imported Engineering Patterns

The framework should incorporate useful public skill patterns as neutral practices, not as private or vendor-locked copies.

- PR review should use high-signal filtering: stop on closed/draft/trivial/already-reviewed PRs, run independent reviewers when available, validate each candidate issue before reporting, dedupe comments, and avoid comments for lint-only or speculative concerns. Public review surfaces should use inline root-cause threads with practical failure examples, safe GitHub suggestion blocks when complete, no monolithic review body, no validation transcript boilerplate, and no AI attribution.
- Requirements work should use grilling: ask one material question at a time, propose a recommended answer, inspect source evidence before asking, and capture resolved terminology or irreversible decisions.
- Ticketing should use vertical slices: each ticket should be independently grabbable, demoable or verifiable, and sized for one PR.
- Issue triage should use explicit states: not enough information, ready for an agent, ready for a human, will not do, or the repo's local equivalents.
- Implementation workflows should preserve feedback loops: diagnosis before fixes, red-green-refactor when practical, and validation tied to behavior.
- Delivery work should derive acceptance examples first, add only checks that catch an owned failure, inspect a rendered slice before propagating UI layout, and close with a per-outcome evidence map (`DELIVERY_QUALITY.md`).
- Architecture hardening should look for shallow modules, scattered concepts, weak test seams, and places where deeper interfaces improve locality and AI navigability.
- Long work should produce compact handoffs instead of carrying raw transcripts forward.
- Directive and pattern learning should challenge journals, memories, cached
  conclusions, and prior project patterns for fit, drift, hidden confounders,
  causal overfitting, and current evidence before promotion or reuse.

## Repo-Local Skill Examples

Use repo-local skills when a workflow is valuable but not universal.

- `execution-framework`: repo-local sequence for analyze, scan, plan, architect, delegate, integrate, validate.
- `architecture-review`: repo-local architecture, dependency, data-flow, and security review.
- `object-calisthenics`: code quality doctrine for tiny units, low coupling, guard clauses, and explicit names.
- `design-contract-review`: review changed UI against approved designs and runtime contracts.
- `ticket-first-delivery`: issue-tracker workflow for status, acceptance criteria, evidence, and follow-ups.
- `release-readiness`: deployment, rollback, environment, migration, and monitoring readiness.
- `context-acceleration`: repo-local rules for an adopted graph or wiki accelerator - generation, freshness gate, ignore policy, and advisory boundary.

## Skill Shape

Create each skill as:

```text
<skills-root>/<skill-name>/SKILL.md
```

Recommended content:

```md
---
name: <skill-name>
description: <when this skill must be used>
---

# <Skill Name>

## Trigger

Use this skill when...

## Workflow

1. ...
2. ...
3. ...

## Guardrails

- ...

## Output

Report...
```

## Skill Design Rules

- One skill should cover one recurring workflow.
- Trigger text should be concrete.
- If a skill should translate a user phrase into a runtime routing decision,
  include the exact phrase in the trigger description and define what it
  authorizes, what it does not force, and which safety, privacy, budget, and
  validation checks still apply.
- If a skill wraps a context accelerator, keep it tool-specific and repo-local
  unless the behavior is broadly portable. Define the freshness gate, generated
  artifact policy, operator documentation package, secret exclusion, allowed
  commands, and the rule that graph or wiki claims are advisory until verified
  against primary sources.
- Workflow steps should be ordered.
- Guardrails should describe what the agent must not do.
- Output requirements should be easy to check.
- Keep examples neutral.
- Avoid private names, URLs, credentials, or closed-scope facts.

## Promotion Rules

Promote repeated behavior to the narrowest useful durable layer:

- Global baseline: applies to all agent work.
- Global skill: repeatable workflow across many repos.
- Parent instruction file: shared convention across a workspace.
- Repo instruction file: architecture or process rule for one repo.
- Repo-local skill: repeated specialized workflow for one repo.
- Automated guard: rule can be checked reliably by lint, tests, CI, or scripts.

## Continuous Learning Loop

After each substantial task, ask:

1. Did the agent repeat a useful workflow?
2. Did the agent miss a rule that should become explicit?
3. Did validation reveal a recurring failure mode?
4. Did a repo-specific convention need a clearer home?
5. Can the lesson be enforced automatically?

If yes, propose one of:

- Add or update a global skill.
- Add or update a repo-local skill.
- Add or update a repo instruction.
- Add a checklist item.
- Add a validation gate.
- Add an automated rule.

Human approval should be required before changing shared skill policy.

When the lesson affects framework installation, adapters, load profiles, or harness capability detection, update `FRAMEWORK_MANIFEST.md` and the relevant adapter or adoption docs in the same change set.

## Anti-Patterns

- Do not put secrets, credentials, sensitive data, or private endpoints in skills.
- Do not copy one repo's architecture into another repo without validating fit.
- Do not add script-backed skills casually.
- Do not create overlapping skills with unclear precedence.
- Do not let skills silently conflict with repo instructions.
