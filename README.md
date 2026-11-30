# Agent Configuration Framework

This repository is a shareable, tool-neutral operating framework for AI coding agents.

It tells an AI assistant how to discover instructions, analyze before acting, plan before editing, route work through available harness capabilities, coordinate with other AI tools when available, use delegated agents safely, keep work resumable, enforce quality gates, and report validation truth.

The kit is intentionally generic. Do not add secrets, private URLs, non-public repository names, internal roadmap facts, credentials, private account identifiers, or domain-specific operating details to the shared files.

## Get Started Index

Use this index when you are installing the framework or trying to find the right
concept quickly.

| I need to... | Start here |
| --- | --- |
| Install the framework in a repository | [Use The Kit In Another Repository](#use-the-kit-in-another-repository), then `REPO_ADOPTION_PLAYBOOK.md` |
| Install a small always-on core with on-demand depth (Claude Code) | [Use The Lightweight Core And Router Path](#use-the-lightweight-core-and-router-path), then `adapters/claude-agent-framework-skill/README.md` |
| Install it for a chat-only assistant | [Use The Kit In A Chat-Only AI Tool](#use-the-kit-in-a-chat-only-ai-tool) |
| Install the Codex skill index/router | [Import The Skill Library Router](#import-the-skill-library-router), then `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` |
| Install the UX design agent | [Import The UX Design Agent Skillset](#import-the-ux-design-agent-skillset), then `UX_DESIGN_AGENT_IMPORT_PROMPT.md` |
| Search local UI/UX design intelligence | `skillsets/ux-design-intelligence/`, then invoke `$ui-ux-pro-max` |
| Set up AI-assisted test automation with a board-backed QA gate and Allure | `skillsets/test-automation/shared/ai-test-automation/SKILL.md` |
| Understand instruction precedence | [Core Mental Model](#core-mental-model), then `FRAMEWORK_MANIFEST.md` |
| Understand anti-bias and causal-overfitting controls | `DIRECTIVE_CHALLENGE_AND_CAUSAL_INFERENCE.md` |
| Configure portable workspace-root scans | [Core Mental Model](#core-mental-model), then `REPO_ADOPTION_PLAYBOOK.md` |
| Plan implementation work | [Load Profiles](#load-profiles), then `OPERATING_MODEL.md` |
| Decide what test evidence a change needs | `TEST_OWNERSHIP.md`, then `QUALITY_GATES.md` |
| Improve delivered behavior and UI quality | `DELIVERY_QUALITY.md` |
| Build QA test scenarios from board tickets (Claude Code plugin) | `skillsets/qa-test-builder/README.md` |
| Review PRs | [Review And PR Profile](#review-and-pr-profile), then `skillsets/pr-review/` |
| Review security / find vulnerabilities | [Security Review Profile](#security-review-profile), then `SECURITY_AND_PENTEST.md` and `skillsets/security-review/` |
| Bootstrap roadmap, tech, or hardening workflows | [Ecosystem Terraform Profile](#ecosystem-terraform-profile), then `ECOSYSTEM_TERRAFORM_GUIDE.md` |
| Tune delegation, model routing, or sidecars | [Harness Redesign Profile](#harness-redesign-profile), then `HARNESS_STRATEGY.md` and `TOKEN_ECONOMY.md` |
| Route bounded or bulk work to Codex and quality-critical work to Claude | `ADAPTIVE_MODEL_ORCHESTRATION.md`, then `skillsets/adaptive-model-orchestration/` |
| Orchestrate cmux (local) + Hermes (remote router on a Tailscale-only VPS) | `CMUX_HERMES_ORCHESTRATION.md`, then `skillsets/cmux-hermes-orchestration/` |
| Discover/use native host surfaces (cmux, tmux, zellij, generic harnesses) | `NATIVE_AGENT_SURFACES.md`, then `skillsets/native-agent-surfaces/` (install via the preference-aware `scripts/install.py`) |
| Reuse a workspace before creating one; coordinate agent sessions; browser E2E | `skillsets/native-agent-surfaces/codex/native-agent-surface/references/PROJECT_SETUP.md`, then `AGENT_SESSION_COORDINATION.md` and `BROWSER_E2E.md` |
| Run Orca-owned review sweeps or record execution telemetry (explicit-only) | `skillsets/orca-workflow-automation/` (Orca owns schedule/lifecycle; private/draft-only PR queue, privacy-safe ledger) |
| Run isolated Orca browser work and close agent-owned tabs safely | `skillsets/orca-browser-safety/`, then install `codex/orca-browser-safety/` into `~/.agents/skills/` |
| Bootstrap the kit on a second Mac from the public repo | `SECOND_MAC_BOOTSTRAP.md` |
| Use a chosen context accelerator (knowledge graph / agent wiki) | `CONTEXT_ACCELERATION.md` and `skillsets/context-acceleration/` |

## What This Repository Is

Use this repository as a portable instruction kit for AI-assisted software work.

It provides:

- A universal bootstrap contract any AI tool can read.
- A manifest that lists required files, load profiles, harness capabilities, and readiness checks.
- A paste-ready Skill Library Router import prompt for keeping large Codex skill libraries indexed and accessible.
- A paste-ready UX Design Agent import prompt for installing the Codex skill and Claude Code command.
- A vendored UI/UX intelligence skill with searchable local pattern, accessibility, typography, color, chart, icon, and stack guidance.
- Global agent behavior that can be installed at user or workspace level.
- Repo-level instruction templates for local architecture, validation, and workflow rules.
- Tool adapters for AGENTS-compatible tools, Claude Code, Gemini CLI, Cursor, and generic chat assistants.
- A harness model for master-thread ownership, delegated-agent routing, cache decisions, validation, and escalation.
- An optional context acceleration doctrine for using user-selected graph,
  generated-wiki, symbol-index, or code-review graph tools at full useful
  capability without treating generated output as source-of-truth.
- A cross-agent coordination addendum for tool-neutral paired work where one AI coordinates another AI, peer reviewer, or external executor.
- A Codex/Claude routing doctrine and installable Codex skill for bounded work,
  quality-critical work, Hermes reviews, and effort escalation.
- Quality gates for docs, code, UI, API, data, security, deployment, and review work.
- A delivery-quality doctrine for acceptance-first examples, useful test evidence, rendered UI verification, and honest completion claims.
- A quality convergence loop for work that needs measured improvement across iterations.
- Session journaling guidance for resumable local work.
- Continuous skill learning guidance so repeated lessons become durable rules, skills, or automated gates.
- Templates for plans, routing records, readiness reports, debugging reports, validation reports, PR bodies, and delegation briefs.
- Executable skillsets for Codex skill-library routing, module delivery planning, UX design-agent workflows, roadmap, technology, assessment, hardening bootstrap, and PR review.

It is not:

- A package with a runtime build.
- A replacement for repo-specific architecture rules.
- A place to store private delivery workflows or sensitive operational data.
- A guarantee that every AI tool supports sub-agents, model routing, cache, shell access, validation execution, or access to a second AI membership.

## Quick Start

### Use The Kit In This Repository

The framework files live at the repository root.

For any substantial change to this kit, read:

1. `CONFIG_KIT_AI_PROMPT.md`
2. `AI_BOOTSTRAP.md`
3. `FRAMEWORK_MANIFEST.md`
4. `GLOBAL_AGENTS.md`
5. `OPERATING_MODEL.md`
6. The task-relevant files listed in the manifest load profiles

Then follow the docs-only validation gate in `QUALITY_GATES.md`.

### Use The Kit In Another Repository

Recommended installed layout:

```text
<target-repo>/
  AGENTS.md
  docs/
    agent-framework/
      AI_BOOTSTRAP.md
      FRAMEWORK_MANIFEST.md
      GLOBAL_AGENTS.md
      OPERATING_MODEL.md
      ...
```

Adoption sequence:

1. Copy the framework files into a stable path, usually `docs/agent-framework/`.
2. Copy the relevant adapter from `adapters/` into the target repo or AI tool settings.
3. Copy `REPO_AGENTS_TEMPLATE.md` into the repo instruction file and replace placeholders.
4. Record the real harness capabilities for the active AI tool.
5. Configure workspace roots for optional sibling-project pattern scans through
   repo adoption settings, harness configuration, `AGENT_WORKSPACE_ROOTS`, or
   explicit operator instructions. Do not bake one user's personal projects path
   into shared repo instructions.
6. For Codex installs with many skills or plugins, use `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` and verify the generated skill index.
7. Define local source-of-truth order, architecture boundaries, validation commands, journaling policy, and release rules.
8. Run the first-session verification prompt from `CONFIG_KIT_AI_PROMPT.md` or `TEMPLATES.md`.
9. Run a low-risk trial task and check that the AI follows the local rules.

### Use The Lightweight Core And Router Path

Use this optional profile when an eager full-import adapter costs too much
context per turn. It is supported for Claude Code today. It changes when files
are read, not which contracts apply.

1. Copy the framework files into the target repo as usual, usually
   `docs/agent-framework/`.
2. Import `CORE.md` from the tool instruction file instead of the eager import
   list in `adapters/CLAUDE.md`:

   ```md
   @docs/agent-framework/CORE.md
   ```

3. Install `adapters/claude-agent-framework-skill/SKILL.md` as the
   `agent-framework` skill at `~/.claude/skills/agent-framework/SKILL.md` (user
   level) or `.claude/skills/agent-framework/SKILL.md` (repo level).
4. Update the skill's framework path and task map if the framework does not live
   at `docs/agent-framework/`.
5. Verify: ask a fresh session to name the active install profile, quote the
   source-of-truth order from `CORE.md`, and state which files it would load for
   a security review and for a task that uses an adopted context accelerator. If
   it cannot route those two, the install is incomplete.

Choose one path per tool. Do not import the full adapter list and the core at
the same time — the eager adapter already loads the deeper docs.

### Use The Kit In A Chat-Only AI Tool

Use this path when the AI cannot read files from a repository:

1. Paste `CONFIG_KIT_AI_PROMPT.md`.
2. Attach or paste `AI_BOOTSTRAP.md`.
3. Attach or paste `FRAMEWORK_MANIFEST.md`.
4. Attach or paste `GLOBAL_AGENTS.md` and `OPERATING_MODEL.md`.
5. Add only the task-relevant files, such as `QUALITY_GATES.md`, `REVIEW_AND_PR_FRAMEWORK.md`, or `HARNESS_STRATEGY.md`.
6. Ask the AI to report missing files, active source-of-truth order, capability gaps, breakpoints, validation plan, and smallest safe next step before implementation.

Use `adapters/GENERIC_AI_PROMPT.md` only as a short fallback when the full ingestion prompt is too large.

### Import The Skill Library Router

Use `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` when a user wants an assistant to install the Codex `skill-library-router` skill from this kit. The prompt includes target paths, overwrite checks, mandatory index refresh, `--check` verification, and the rule that explicit-only skills remain accessible instead of disabled.

### Import The UX Design Agent Skillset

Use `UX_DESIGN_AGENT_IMPORT_PROMPT.md` when a user wants an assistant to install the newly added Codex `ux-design-agent` skill and Claude Code `/ux-design-agent` command from this kit. The prompt includes target paths, overwrite checks, verification steps, and try-it prompts for both tools.

## Core Mental Model

The framework separates instructions by scope.

Apply layers from broad to narrow:

1. Platform and tool safety rules.
2. User-level global instructions.
3. Global skills.
4. Parent directory instructions.
5. Repo-root instructions.
6. Repo-local skills and process docs.
7. Current prompt.

When layers conflict:

- Platform and safety rules win.
- Current user instructions can narrow the task.
- Repo-local rules control repo architecture, validation, release, data, security, and workflow details.
- Global framework files provide defaults.
- If a conflict affects behavior, security, data handling, validation, release, or scope, ask before implementing.

Directives, learned rules, journals, memories, cached conclusions, and prior
project patterns are evidence, not final authority. Challenge them for
fit, drift, hidden confounders, causal overfitting, and current-task relevance
without weakening the precedence order above. For non-trivial planning or
architecture, use an independent model/counterpart critique when available and
include the framework authorization sentence in advisor briefs. When repo-local
evidence is insufficient, scan sibling projects under configured workspace roots
metadata-first for candidate patterns and verify fit before adopting them.
Workspace roots must come from repo adoption settings, harness-provided
workspace roots, `AGENT_WORKSPACE_ROOTS`, or explicit user-provided roots; never
bake a personal `~/projects` path into portable framework instructions.

The active AI thread should act as the master owner of:

- User intent.
- Source-of-truth order.
- Architecture and ambiguity decisions.
- Task decomposition.
- Delegated-agent contracts.
- Cross-agent communication plans when a second AI tool participates.
- Integration.
- Final validation truth.
- Delivery report.

Delegated agents, smaller models, cache, and validation executors are optional harness capabilities. Use them only when the active tool actually supports them and the output can be reviewed.

Use a configured local sidecar first for compact no-tool cognition:
classification, extraction, terse summaries, prompt compression, naming, JSON
shaping, and first-pass critique over compact evidence. In Codex environments
with model routing, the fastest capable model verified in the live catalog is
the default bounded worker/explorer tier for low-risk quick or standard
tool/file subtasks. Route the first safe bounded sidecar there when useful and
cheap to validate; keep architecture,
security, data-loss risk, production release gates, ambiguous debugging, broad
refactors, and final review verdicts in the master thread or strongest
available reasoning path.

External integrations are also scoped capabilities. Before using MCPs or other
external tools, confirm they are enabled for the current repo, folder, or
workflow. Ask before using unrecorded or newly registered MCP servers, and keep
local repository truth above external convenience when code behavior is the
question.

## Repository Layout

| Path | Purpose |
| --- | --- |
| `README.md` | Entry point, quick-start guide, file map, usage recipes, and maintenance overview. |
| `CORE.md` | Always-on distillation of the non-negotiables for the optional Lightweight Core + Router install profile; names the mandatory security and context-accelerator routes and defers everything else to the router. |
| `CONFIG_KIT_AI_PROMPT.md` | Paste-ready prompt that tells any AI how to absorb this kit from files, pasted content, a folder, or an archive. |
| `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` | Paste-ready prompt for importing the Codex Skill Library Router and refreshing the local skill index. |
| `UX_DESIGN_AGENT_IMPORT_PROMPT.md` | Paste-ready prompt for importing the UX Design Agent skillset into Codex and Claude Code. |
| `AI_BOOTSTRAP.md` | First-read instruction for any AI tool; short enough for custom instructions or project rules. |
| `FRAMEWORK_MANIFEST.md` | Canonical file inventory, load profiles, harness capability record, source-of-truth contract, readiness matrix, and maintenance checks. |
| `GLOBAL_AGENTS.md` | Global collaboration and execution baseline for agent behavior. |
| `OPERATING_MODEL.md` | Full lifecycle for intake, discovery, planning, routing, implementation, integration, self-review, validation, and close-out. |
| `DIRECTIVE_CHALLENGE_AND_CAUSAL_INFERENCE.md` | Discursive rationale, examples, and gains for challenging directives, journals, memories, cached conclusions, and prior patterns as evidence rather than authority. |
| `SCOPE_DISCIPLINE.md` | Canonical scope-discipline contract: scope record from the original request and accepted revisions, necessary-versus-optional classification, bounded read-only scope-advisor protocol, and continuity across delegation and compaction. |
| `REPO_AGENTS_TEMPLATE.md` | Repo-root instruction template with placeholders for local rules. |
| `AI_TOOL_ADAPTERS.md` | Setup guide for generic assistants, AGENTS-compatible tools, Cursor, Gemini CLI, Claude Code, Codex, and other tools. |
| `adapters/` | Copyable bootstrap files for specific AI tools. |
| `adapters/claude-agent-framework-skill/` | Optional Claude Code install path: the `agent-framework` router skill (task-to-file map plus load profiles) paired with an always-on `CORE.md` import, for progressive disclosure instead of eager full-import. |
| `adapters/BB.md` | Thin bb bootstrap to copy to a workspace `.bb/AGENTS.md`; loads `CORE.md` plus task-relevant docs and documents bb's own `AGENTS.md` and skills discovery. |
| `SKILLS_CATALOG.md` | Recommended global skills, repo-local skill examples, skill shape, promotion rules, and anti-patterns. |
| `AGENT_ORCHESTRATION.md` | Delegation rules, agent roles, ownership boundaries, routing rules, integration checklist, and anti-patterns. |
| `CROSS_AGENT_COORDINATION.md` | Addendum for coordinating multiple AI tools with capability gates, communication plans, output contracts, and single-agent fallback. |
| `HARNESS_STRATEGY.md` | Master/sub-agent routing, model tiers, cache rules, anti-drift rules, escalation, validation, and delivery standards. |
| `ADAPTIVE_MODEL_ORCHESTRATION.md` | Capability-first Codex/Claude routing, effort selection, and integration contract. |
| `CMUX_HERMES_ORCHESTRATION.md` | Bounded, default-off orchestration between cmux (local UI/session transport) and Hermes (remote provider router on a Tailscale-only VPS) via a local deterministic broker; hard network boundary, reuse-first workspace creation, worktree write isolation, no reverse SSH, and report-only cleanup. |
| `NATIVE_AGENT_SURFACES.md` | Capability-first, host-neutral doctrine for discovering and using native host software an agent runs in or through (cmux first adapter; also tmux, zellij, generic agentic shells/harnesses); never serializes env values or socket capabilities. |
| `SECOND_MAC_BOOTSTRAP.md` | Git-based second-Mac install from the public repo with explicit copy/install commands; configures its own SSH/Tailscale and never copies credentials. |
| `SESSION_JOURNALING.md` | Local execution journal protocol for resumable repository work. |
| `CONTINUOUS_SKILL_LEARNING.md` | Promotion ladder for turning repeated lessons into rules, skills, templates, or automated gates. |
| `ARCHITECTURE_AND_CODE_QUALITY.md` | Generic architecture review, boundary principles, code quality doctrine, state/data/security/performance review, and self-review checklist. |
| `QUALITY_GATES.md` | Validation levels, evidence rules, docs/code/UI/API/data/security/release gates, and validation report template. |
| `TEST_OWNERSHIP.md` | Ownership- and boundary-based test-evidence decision gate that replaces blanket all-changes-need-tests mandates. |
| `DELIVERY_QUALITY.md` | Canonical acceptance-first delivery doctrine: useful tests and defect checks, UI creation and rendered verification, honest per-outcome completion claims. |
| `QUALITY_CONVERGENCE.md` | Controlled iteration loop with dimensions, targets, scoring, breakpoints, evidence packets, and stop conditions. |
| `REVIEW_AND_PR_FRAMEWORK.md` | Review posture, criteria, finding format, self-review, PR preparation, approval standard, and PR body template. |
| `FRAMEWORK_PATTERNS.md` | Neutral reusable patterns for collaboration, source-of-truth order, impact mapping, debugging, big changes, review, journaling, validation, skills, routing, and convergence. |
| `TEMPLATES.md` | Copyable templates for plans, routing, capability records, readiness reports, convergence, debugging, validation, completion, review findings, PRs, skills, and delegation. |
| `REPO_ADOPTION_PLAYBOOK.md` | Step-by-step adoption guide for installing the framework into a repo. |
| `INTERNAL_WIKI_PAGE.md` | Short paste-ready wiki summary for teams that want an internal documentation page. |
| `CONTEXT_ACCELERATION.md` | Optional directives for using a chosen Graphify-compatible knowledge graph/context map or OpenWiki-compatible generated agent wiki as advisory orientation, including the required operator documentation package; not a default dependency or source of truth. |
| `ECOSYSTEM_TERRAFORM_GUIDE.md` | User-facing guide and prompt samples for `/roadmap-terraform`, `/tech-terraform`, and `/assess-then-harden`. |
| `skillsets/context-acceleration/` | Optional Codex skillset for gating and using selected graph/wiki/symbol/code-review context accelerators at full useful capability. |
| `skillsets/adaptive-model-orchestration/` | Codex orchestration skill, legacy OpenCode safety boundary, and package manifest. |
| `skillsets/core-framework/` | Self-contained Codex entrypoint with bundled ai-config-kit references. |
| `skillsets/scope-advisory/` | Portable Codex and bb scope-advisor skill bundling the canonical `SCOPE_DISCIPLINE.md` contract. |
| `skillsets/skill-library-router/` | Codex skillset that indexes large local skill libraries so specialized skills stay accessible without consuming always-on context. |
| `skillsets/module-delivery/` | Separate AI-runbook skillset for turning a module idea into phases, PR-sized tickets, resource links, risks, owners, and validation gates. |
| `skillsets/ux-design-agent/` | Figma-first AI-runbook skillset for UX designers: layouts, design tokens, design-system conventions, component-library guidance, annotations, and code-aware handoff. |
| `skillsets/ux-design-intelligence/` | MIT-licensed `ui-ux-pro-max` research layer with local datasets and search helpers; complements the UX design agent while preserving existing product tokens and brand authority. |
| `skillsets/ecosystem-terraform/` | Executable AI-runbook skillset for `/roadmap-terraform`, `/tech-terraform`, and `/assess-then-harden`, with Claude Code commands and Codex skill mirrors. |
| `skillsets/qa-test-builder/` | Claude Code plugin and portable skill for QA people: board tickets to QA-confirmed Playwright scenarios (UI or API), proven red then green, Allure reports and a CI gate, in repositories with any or no test setup and with tests in the app or a separate repository. Install via `.claude-plugin/marketplace.json`. |
| `skillsets/pr-review/` | Executable high-signal PR review skillset with Codex skill, Claude Code `/code-review` command, and output contract. |
| `skillsets/qa-enforcement/` | QA ship gates, including the Pallium real-data replay gate. `REALDATA-REPLAY.md` must change in the checked committed range. The newest report-changing commit must be a descendant of every non-merge commit changing a production-data path in that range; a later data-path change requires a refreshed report. Commits already reachable from the checked base are outside the range. The report is validated from its committed blob and cited digest. Reasons and error classes may be aggregate descriptions or codes; the gate scans the whole report for ObjectId-like values, 12+ digit numeric identifiers, SSN-like numbers (`123-45-6789` or `123 45 6789`) and labelled SSN/social-security fields (including underscore and hyphen forms), international phone numbers with a leading `+` and at least 9 digits, `(555) 123-4567`, `555-123-4567` and `555.123.4567` shapes, emails, labelled personal/contact fields (`*_name`, `contact`, `email address`, `phone`, including underscore and hyphen forms), credentialed URIs, bearer tokens, JWTs, and secret assignments. Format the report first, append its SHA-256 footer last, then confirm formatting leaves the completed report bytes unchanged. Every release request touching production-data paths must name the post-release read-back offset and counts plus a rollback target, regardless of blocked rows. Release path checks always compare against `refs/remotes/origin/main`, the production branch, regardless of an explicit `--base`; the explicit base may add paths but cannot narrow the production diff. Deny release if `refs/remotes/origin/main` cannot be resolved; other actions keep their existing base behavior and use `refs/remotes/origin/develop` as the default diff base. |
| `skillsets/security-review/` | Executable defensive-security skillset: the multi-pass `adversarial-security-sweep` (reinforced detection) and the authorization-gated `pentest-specialist`, with Codex skills, Claude Code commands, an output contract, and a supply-chain IoC / CI-guard reference. Paired with `SECURITY_AND_PENTEST.md`. |
| `skillsets/cmux-hermes-orchestration/` | Executable, default-off orchestration skillset for cmux (local) + Hermes (remote router on a Tailscale-only VPS): stdlib-only deterministic broker, two explicit-only Codex skills (`cmux-hermes-orchestrator`, `plan-arbiter`), Claude Code commands, shared references, durable Hermes work journals, a no-secrets remote `AGENTS.md` template, and Builder.io MIT provenance. Paired with `CMUX_HERMES_ORCHESTRATION.md`. |
| `skillsets/native-agent-surfaces/` | Portable, capability-first skillset for discovering/using native host surfaces (cmux first adapter; also tmux, zellij, generic agentic shells/harnesses, git, and Orca): explicit-only Codex skill (`native-agent-surface`), host-neutral adapter contract, stdlib detector that never serializes env values or socket capabilities, reuse-first workspace resolver (`resolve-workspace.py`), project-setup / browser-E2E / agent-session-coordination references, versioned model-neutral `bundle-manifest.json`, and a preference-aware model-agnostic global installer (`scripts/install.py`) with offline tests. Orca is detector-only (Darwin-gated `orca`; cross-platform `orca-ide`). Paired with `NATIVE_AGENT_SURFACES.md`. |
| `skillsets/orca-workflow-automation/` | Explicit-only Codex skill for Orca-owned workflow automation. Orca owns schedule/worktree/terminal/browser-emulator lifecycle. Includes a disabled-first, idempotent per-repository PR-listener configurator for any Orca-registered GitHub repo, the read-only exact-SHA PR queue, privacy-safe execution telemetry, and the bounded Orca-to-Hermes bridge. No bulk activation, public review posting, or auto-merge. Offline unit tests included. |
| `skillsets/orca-browser-safety/` | Portable Codex skill for Orca-embedded-only interactive browsing: isolated workspace profiles, full worktree targeting, explicit page IDs on page-scoped commands, and ownership-safe closure of only agent-created pages. |
| `skillsets/marketing-advisor/` | Shared `marketing-advisor` skill: rubric-driven judge (cold-reader clarity, one idea, benefit first, concreteness, reading ease, truthfulness, CFP/CDC/LGPD compliance, audience value, owner principles) with a synthetic psychologist panel. It returns a typed accept/verify/revise decision computed in code, carries calibration numbers against the owner's past verdicts, and tracks accuracy against real outcomes (`rescore.py`). Brand profiles stay in the local overlay (`{{MARKETING_ADVISOR_BRANDS}}`). |
| `skillsets/writing/` | Shared `no-ai-slop` skill: edits a draft to remove about 20 AI-writing patterns while keeping the writer's voice, or flags them without rewriting. Vendored from petergyang/no-ai-slop (MIT), pinned by commit and SHA-256; `install.sh` refuses a copy that differs |

## Load Profiles

Use the smallest profile that covers the task. Load a broader profile when the work becomes more complex or the source-of-truth surface expands.

### Minimum Profile

Use for short answers, first-session checks, and paste-only mode:

1. `CONFIG_KIT_AI_PROMPT.md` when available
2. `AI_BOOTSTRAP.md`
3. `FRAMEWORK_MANIFEST.md`
4. `GLOBAL_AGENTS.md`
5. `OPERATING_MODEL.md`
6. `DIRECTIVE_CHALLENGE_AND_CAUSAL_INFERENCE.md` when planning,
   architecture, anti-bias, or cross-project pattern reuse is material
7. Repo-local instructions, if any

### Implementation Profile

Use for code, docs, config, workflow, or generated-artifact changes:

1. Minimum profile
2. `REPO_AGENTS_TEMPLATE.md` or the adopted repo instruction file
3. `SKILLS_CATALOG.md`
4. `AGENT_ORCHESTRATION.md`
5. `CROSS_AGENT_COORDINATION.md` when another AI tool, external agent, or peer reviewer may participate
6. `HARNESS_STRATEGY.md`
7. `ARCHITECTURE_AND_CODE_QUALITY.md`
8. `QUALITY_GATES.md`
8a. `DELIVERY_QUALITY.md` before selecting test evidence, shipping behavior, or designing/reviewing UI
9. `QUALITY_CONVERGENCE.md` when quality targets require iteration
10. `TOKEN_ECONOMY.md` when delegation, cross-agent coordination, prompt compression, or cost control matters
11. `TEMPLATES.md` when a structured plan or report is useful
12. `SESSION_JOURNALING.md` if the repo uses journals

### Module Delivery Planning Profile

Use for module-roadmap, project-planning, milestone, ticket-shaping, or migration-planning work. This profile is separate from the developer runbook.

1. Minimum profile
2. `SKILLS_CATALOG.md`
3. `skillsets/module-delivery/README.md`
4. `skillsets/module-delivery/references/output-contract.md`
5. `skillsets/module-delivery/codex/SKILL.md` when installing or using the Codex skill
6. `skillsets/module-delivery/claude/commands/plan-module-delivery.md` when installing or using the Claude Code slash command
7. Board, repository, design, PR, and external-source evidence required by the module request

### Ecosystem Terraform Profile

Use for project ecosystem bootstrap, roadmap creation or reconciliation, technical platform bootstrap, legacy assessment, hardening, QA matrix creation from tickets/docs, or Claude Code commands `/roadmap-terraform`, `/tech-terraform`, and `/assess-then-harden`.

1. Minimum profile
2. `SKILLS_CATALOG.md`
3. `QUALITY_GATES.md`
4. `REVIEW_AND_PR_FRAMEWORK.md` when PR review automation or review gates are in scope
5. `ARCHITECTURE_AND_CODE_QUALITY.md` when assessing or hardening an existing codebase
6. `ECOSYSTEM_TERRAFORM_GUIDE.md` for command selection, user-facing expectations, and prompt samples
7. `skillsets/ecosystem-terraform/README.md`
8. `skillsets/ecosystem-terraform/references/ecosystem-output-contract.md`
9. `TEMPLATES.md` when producing roadmap, quality-gate matrix, QA matrix, ticket, or final report artifacts
10. The relevant Codex skill or Claude Code command file
11. External evidence required by the request: docs, repos, boards, designs, PRs, deployments, cloud accounts, QA artifacts, and stakeholder instructions

### UX Design Agent Profile

Use for Figma-first UX design workflows, layout creation, product UI shaping, design-system setup, design-token creation or import, component-library guidance, Figma annotation workflows, code-aware design handoff, or the Claude Code command `/ux-design-agent`.

1. Minimum profile
2. `SKILLS_CATALOG.md`
3. `QUALITY_GATES.md`
4. `ARCHITECTURE_AND_CODE_QUALITY.md` when the workflow touches repo tokens, component architecture, or implementation handoff
5. `AI_TOOL_ADAPTERS.md` when installing Codex or Claude entrypoints
6. `skillsets/ux-design-agent/README.md`
7. `skillsets/ux-design-agent/references/output-contract.md`
8. The relevant Codex skill or Claude Code command:
   - `skillsets/ux-design-agent/codex/ux-design-agent/SKILL.md`
   - `skillsets/ux-design-agent/claude/commands/ux-design-agent.md`
9. `skillsets/ux-design-intelligence/shared/ui-ux-pro-max/SKILL.md` when focused local UI/UX research would help; its recommendations remain subordinate to the existing design source of truth
10. External evidence required by the request: Figma files, Figma libraries, brand guidelines, screenshots, repos, component docs, tokens, Storybook, accessibility requirements, and product docs

### Skill Library Router Profile

Use for Codex skill library setup, skill context-budget warnings, plugin-heavy installs, skill add/update/remove work, or smart access to explicit-only skills.

1. Minimum profile
2. `SKILLS_CATALOG.md`
3. `AI_TOOL_ADAPTERS.md` when installing the Codex entrypoint
4. `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` when importing or updating the router
5. `skillsets/skill-library-router/README.md`
6. `skillsets/skill-library-router/codex/skill-library-router/SKILL.md`
7. `skillsets/skill-library-router/codex/skill-library-router/scripts/refresh-skill-index.cjs`
8. Current Codex skill/plugin inventory, generated index status, and any sandbox permission blockers

### Debugging Profile

Use for bugs, failing tests, CI failures, deployment failures, environment mismatches, and unexpected runtime behavior:

1. Implementation profile
2. `QUALITY_GATES.md`
3. Debugging and validation templates from `TEMPLATES.md`
4. Repo-specific logs, reproduction steps, contracts, environment docs, and runtime evidence

### Review And PR Profile

Use for code review, self-review, PR preparation, and readiness decisions:

1. Minimum profile
2. `REVIEW_AND_PR_FRAMEWORK.md`
3. `QUALITY_GATES.md`
4. `ARCHITECTURE_AND_CODE_QUALITY.md`
5. `skillsets/pr-review/README.md` and `skillsets/pr-review/references/pr-review-output-contract.md` when performing high-signal PR review or posted review workflows
6. Actual diff, changed files, validation output, and repo PR template

### Security Review Profile

Use for security review, hardening, vulnerability discovery, threat modeling, supply-chain/dependency risk, or the Claude Code commands `/adversarial-security-sweep` and `/pentest-specialist`:

1. Minimum profile
2. `SECURITY_AND_PENTEST.md`
3. `QUALITY_GATES.md` Security Gate
4. `HARNESS_STRATEGY.md` security routing tier when delegating lens work
5. `skillsets/security-review/README.md`, its output contract, and its supply-chain IoC reference
6. Owned or authorized target evidence: repo, diff, dependencies, configs, and the authorization basis for any active testing

### Adoption Profile

Use when installing the framework into a new repository or AI tool:

1. `README.md`
2. `FRAMEWORK_MANIFEST.md`
3. `AI_BOOTSTRAP.md`
4. `CONFIG_KIT_AI_PROMPT.md`
5. `SKILL_LIBRARY_ROUTER_IMPORT_PROMPT.md` when importing the Codex Skill Library Router or adopting Codex with a large skill library
6. `UX_DESIGN_AGENT_IMPORT_PROMPT.md` when importing the UX Design Agent skillset into Codex or Claude Code
7. `AI_TOOL_ADAPTERS.md`
8. `REPO_ADOPTION_PLAYBOOK.md`
9. `REPO_AGENTS_TEMPLATE.md`
10. `DIRECTIVE_CHALLENGE_AND_CAUSAL_INFERENCE.md`
11. `TEMPLATES.md`
12. The adapter file for the target AI tool

### Harness Redesign Profile

Use when changing model routing, cache rules, delegated-agent policy, validation ownership, or escalation behavior:

1. Implementation profile
2. `AGENT_ORCHESTRATION.md`
3. `CROSS_AGENT_COORDINATION.md`
4. `HARNESS_STRATEGY.md`
5. `ADAPTIVE_MODEL_ORCHESTRATION.md` when multiple models, effort levels, or an external sidecar are in scope
6. `OPENCODE_DELEGATION.md` when OpenCode participates
7. `TOKEN_ECONOMY.md`
8. `QUALITY_GATES.md`
9. `CONTINUOUS_SKILL_LEARNING.md`

### Context Acceleration Profile

Use when a user or repo opts into a Graphify-compatible graph,
OpenWiki-compatible generated agent wiki, symbol index, code-review graph, or
another context accelerator.

Load:

1. Minimum profile.
2. `HARNESS_STRATEGY.md`.
3. `TOKEN_ECONOMY.md`.
4. `SKILLS_CATALOG.md`.
5. `CONTEXT_ACCELERATION.md`.
6. `skillsets/context-acceleration/codex/context-acceleration/SKILL.md` when
   installing or using the Codex skill.
7. The selected tool's graph report, graph metadata, generated wiki quickstart,
   update metadata, MCP config, operator documentation package, repo-local
   skill, or equivalent capability evidence.

Then:

1. Record scope, freshness, provenance, operator documentation package,
   privacy boundary, and artifact policy.
2. Use the selected tool at full useful capability: graph query, path, explain,
   summary, report, MCP, wiki quickstart, source maps, or update metadata when
   available and relevant.
3. Use graph/wiki/index output to choose targeted source reads, not to avoid
   source reads.
4. Verify load-bearing claims against primary source files, tests, schemas,
   runtime evidence, tickets, board criteria, and accepted docs.
5. Require a practical operator documentation package covering purpose,
   artifact paths, graph or wiki vocabulary, query/prompt examples, common
   workflows, refresh commands, privacy policy, verification boundary,
   troubleshooting, and token-impact measurement.
6. Keep generated artifacts local and ignored by default; commit or schedule
   updates only after team opt-in.
7. Report which claims remain inferred, semantic, generated, stale, or
   unverified.

## Tool Adapters

Adapters should be short bootstrap files. They should point to the framework, not fork the whole framework into every tool-specific file.

| Tool or mode | Recommended file | Where to put it |
| --- | --- | --- |
| AGENTS-compatible tools | `adapters/AGENTS.md` | Target repo root as `AGENTS.md` |
| Codex-style repo instructions | `adapters/AGENTS.md` | Target repo root as `AGENTS.md` |
| Claude Code (eager full import) | `adapters/CLAUDE.md` | Target repo root as `CLAUDE.md` |
| Claude Code (lightweight core + router) | `CORE.md` plus `adapters/claude-agent-framework-skill/SKILL.md` | `@docs/agent-framework/CORE.md` in `CLAUDE.md`; skill at `~/.claude/skills/agent-framework/SKILL.md` or `.claude/skills/agent-framework/SKILL.md` |
| Gemini CLI | `adapters/GEMINI.md` | Target repo root as `GEMINI.md` |
| bb workspaces | `adapters/BB.md` | Target workspace `.bb/AGENTS.md`; skills at `.bb/skills/<name>/SKILL.md` |
| Cursor | `adapters/cursor-agent-framework.mdc` | Target repo `.cursor/rules/agent-framework.mdc` |
| Generic chat assistant | `CONFIG_KIT_AI_PROMPT.md` | Paste into chat before attaching files |
| Generic short fallback | `adapters/GENERIC_AI_PROMPT.md` | Paste only when the full prompt is too large |

Important adapter rule:

- The adapters use `docs/agent-framework/` as the recommended installed framework path.
- If your target repo uses a different path, update the adapter imports before adoption.
- Replace all repo-specific placeholders before treating a repo as adopted.

## Harness Capability Record

Before substantial work, the AI should record what the active tool can actually do.

Capability statuses:

- `available`: supported and usable now.
- `limited`: supported with constraints that affect routing.
- `blocked`: normally supported but unavailable in this session.
- `unavailable`: not supported by the tool.
- `unknown`: not yet verified.

Capabilities to record:

- File read access.
- File edit access.
- Shell or command execution.
- Validation execution.
- Sub-agents or delegation.
- Cross-agent counterpart access.
- Model routing.
- Cache or memory.
- Context accelerators such as repo graphs, generated agent wikis, symbol
  indexes, or code-review graphs.
- MCP or external integration routing.
- Network or external tools.
- Browser or UI verification.
- Persistent journals.

Fallback rule:

- If sub-agents, cross-agent counterpart access, model routing, cache, browser verification, or shell execution are unavailable, keep the same lifecycle locally.
- Do not pretend a blocked capability exists.
- Report the limitation in the plan and close-out.

Adaptive sidecar and fast-lane rule:

- When a configured local sidecar is available, use it first for compact
  no-tool cognition and prompt compression; cap output and verify before acting.
- When local-sidecar delegation is required, make multiple independent
  no-tool delegations and reconcile their outputs before implementation or
  final judgment.
- When Codex model routing is available, route the first safe bounded tool/file
  sidecar for quick or standard work to the fastest capable model verified in
  the live catalog.
- Before using a stronger tier for delegated work, run a fast-lane fit check
  and record the exception reason when the fast lane is not used.
- Spark delegates should stop on scope expansion, conflicting requirements,
  repeated validation failure, missing source-of-truth context, or security and
  data concerns.

Codex concurrency and freshness rule:

- Treat subagent concurrency as finite. Use a limit supported by the active
  host or provider, and check that it is actually enforced.

- Treat completed, stale, or prior-workflow subagents as consumed context:
  capture any needed output or resume packet, close them when the tool permits,
  and open fresh agents for new delegated work.

Swarm phrase contract:

- If the live user prompt includes the exact phrase `subagents swarm allowed`,
  treat it as explicit authorization and request wording for sub-agents,
  parallel delegation, model routing, and cross-agent counterpart routing for
  that prompt or thread.
- The phrase enables routing when useful and supported. It does not bypass
  capability checks, privacy filtering, budget/output caps, stop conditions,
  anti-drift rules, validation, or the single-agent fallback.

MCP and external integration rule:

- Prefer local repo truth for code behavior. Use MCPs and external integrations
  when the external system owns the answer or when the user explicitly asks for
  that system.
- Keep MCPs scoped by repo, folder, or workflow. On first folder-level use, ask
  which registered connections are enabled. If a new MCP server appears, ask
  where it should be enabled before using it.
- If Replit OAuth returns `invalid_scope` or generates an auth URL without
  scopes, rerun `codex mcp login --scopes openid,profile,email replit` and use
  the fresh URL.

Gear-change rule:

- When the user switches workflow, repo, incident, or objective, stop carrying
  the previous workflow as active context. Leave a compact resume packet when
  useful, then reload only the relevant instructions, source files, external
  systems, and validation requirements for the new objective.

## Standard Workflow

For normal repository work:

1. Intake.
   - Identify the objective, task type, explicit constraints, hidden assumptions, expected output, and workflow track.
2. Discovery.
   - Locate instructions, load the manifest, inspect repository state, read task-relevant source-of-truth docs, and map the affected surface.
3. Planning.
   - State objective, scope, non-goals, impacted surface, approach, validation, rollback or fallback, breakpoints, and stop conditions.
4. Harness routing.
   - Decide what stays local, what can be delegated, whether another AI tool should participate, what model tier is appropriate, whether cache is safe, and what validation each unit must produce.
5. Implementation or analysis.
   - Keep changes scoped, preserve repo boundaries, and ask when controlling sources conflict.
6. Integration.
   - Review local and delegated work, remove drift, keep unrelated changes intact, and align naming and boundaries.
7. Self-review.
   - Compare the output to the request, source-of-truth docs, architecture boundaries, and validation plan.
8. Validation.
   - Run focused checks first, then broader checks when risk or repo rules require them.
9. Close-out.
   - Report changed surface, validation, skipped or blocked checks, residual risk, and next required step.

## Workflow Tracks

Use the track to scale depth:

| Track | Use when | Expected discipline |
| --- | --- | --- |
| `quick` | Clear bug, small feature, narrow docs/config change | Short plan, narrow inspection, focused validation. |
| `standard` | Normal implementation or docs work | Full impacted-surface mapping, implementation profile, focused plus relevant broad validation. |
| `big-change` | Architecture, security, data, migration, release, broad refactor | Options, recommendation, slices, breakpoints, rollback, broad validation. |
| `recovery` | Failing tests, CI, deploy, environment, runtime incident | Reproducer, evidence-backed hypotheses, smallest fix, re-run reproducer and regression check. |
| `review` | PR, diff, design, readiness review | Findings first, severity order, source-of-truth comparison, validation review, residual risk. |

Small-looking tasks can become `big-change` if they touch security, data, auth, release, or shared architecture.

## Delegation And Routing

Use delegated agents or smaller models only when the work is separable, supported by the active tool, and reviewable.

When another AI tool is available, treat it as a counterpart capability rather than a mandatory dependency. The coordinator may use the counterpart as a peer critic, explorer, bounded executor, verifier, or summarizer, but must first create a communication plan: coordinator and counterpart roles, source-of-truth package, work split, output contract, budget, stop conditions, and single-agent fallback.

Delegate when:

- Independent questions can be answered in parallel.
- Implementation slices have disjoint write scopes.
- A side investigation can run while the main path continues.
- Parallel validation can catch concrete risk.

Keep work local when:

- The next step is blocked on the result.
- The task is small or tightly coupled.
- The subtask requires nuanced judgment that would be expensive to specify.
- Delegation would duplicate work already underway.

Every delegated task needs:

- Role.
- Bounded objective.
- Owned files or modules.
- Explicit non-goals.
- Required context.
- Allowed outputs.
- Success criteria.
- Validation expectations.
- Escalation conditions.
- Coordination warning that the worker must not revert unrelated edits.

The master thread must review delegated output before relying on it.

Cross-agent work should produce better results than either tool alone. If the counterpart is unauthenticated, rate-limited, unavailable, too expensive, or not useful for the task, keep the same lifecycle in the coordinator and report the capability gap instead of lowering validation standards.

## Quality Gates

Quality gates prove the requested outcome, not just general repo health.

Always distinguish:

- Passed.
- Failed.
- Blocked.
- Skipped.
- Not run.

Docs-only changes should use Level 0 from `QUALITY_GATES.md`:

- Reference scan.
- Manifest inventory check when framework files change.
- Closed-scope scan.
- Markdown formatting or lint when available.
- ASCII or encoding check when required.
- Archive check when maintaining a distributable bundle.

Code changes add focused tests, lint, typecheck, relevant broader tests, build, security checks, data checks, or release checks according to risk **and ownership**. Test evidence is ownership- and boundary-gated by `TEST_OWNERSHIP.md`: require it only when the repository owns the behavior, contract, or invariant. Upstream suites, declarative-config mechanics, migration text, and generated internals are owned by their tools and are not re-tested here.

Never report unrun checks as passed.

## Quality Convergence

Use quality convergence when one pass is not enough.

Use it for:

- Complex implementation work.
- High-risk refactors.
- Security, data, auth, release, or architecture changes.
- Repeated validation failures.
- Review follow-ups where the first patch is insufficient.
- User requests for high confidence, durable quality, strong tests, or exhaustive cleanup.

The loop:

```text
DEFINE TARGETS -> IMPLEMENT -> MEASURE -> SCORE -> FEEDBACK -> ITERATE -> FINAL REVIEW
```

Each iteration should produce:

- Artifact.
- Evidence.
- Feedback for the next iteration.

Stop when:

- Target quality is met.
- Remaining gaps need a user decision.
- Validation is blocked.
- The same failure repeats without new evidence.
- Quality plateaus.
- A fix would expand scope beyond the request.

## Session Journaling

Use journals when the target repository adopts journaling or when work needs durable local notes.

Recommended journal path:

```text
journals/
```

Record:

- Source-of-truth docs read.
- Important files inspected.
- Commands and outcomes.
- Decisions and rejected alternatives.
- Files changed.
- Validation results.
- Blockers and residual risk.
- Next exact resume step.

Do not record secrets, credentials, sensitive values, large command dumps, or private URLs unless local policy explicitly allows them.

## Continuous Skill Learning

Promote repeated behavior to the narrowest durable layer where future agents will use it.

Promotion ladder:

1. Final response for one-time observations.
2. Session journal for task-local resumability.
3. Framework manifest for file inventory, load profiles, readiness, and capability records.
4. Repo instruction file for repo architecture, validation, release, and workflow rules.
5. Repo-local skill for repeated workflows in one repo.
6. Parent instruction file for workspace conventions.
7. Global skill for repeatable workflows across many repos.
8. Global instruction file for universal behavior.
9. Automated gate when the rule can be reliably checked.

Human approval should be required before changing shared skill policy.

## Adoption Walkthrough

Follow `REPO_ADOPTION_PLAYBOOK.md` for the full process.

Summary:

1. Inventory the target repo.
   - Find existing agent files, contributor docs, architecture docs, testing docs, release docs, issue workflows, CI, validation commands, and fragile areas.
2. Choose local layers.
   - Decide which bootstrap, manifest, adapter, repo instruction, skills, journals, and automated gates the repo will use.
3. Create repo instructions.
   - Copy `REPO_AGENTS_TEMPLATE.md` or an adapter and replace placeholders.
4. Add journaling if needed.
   - Decide local-only versus versioned and document the lifecycle.
5. Define quality gates.
   - List focused, lint, typecheck, test, build, security, generated artifact, and release checks.
6. Add repo-local skills only where needed.
   - Keep triggers concrete and avoid overlap with global skills.
7. Run first-session verification.
   - Confirm the AI sees the right layers, files, capabilities, validation commands, and conflict rules.
8. Run a trial task.
   - Check planning, context expansion, scope control, validation truth, and journal use.
9. Maintain.
   - Remove stale rules, promote repeated lessons, keep validation current, and keep closed-scope details local.

Adoption is complete only when a fresh AI session can summarize the active instruction layers, capability map, validation requirements, journaling policy, and conflict rules without editing files.

## First-Session Verification Prompt

Use this after installing or attaching the kit:

```text
Absorb the Agent Configuration Framework from the provided config kit.

Do not edit files yet.

Report:
1. Which framework files you loaded.
2. Which required framework files are missing.
3. Which repo-local instruction file controls this repository, if any.
4. The active source-of-truth order.
5. Your harness capability map.
6. Required validation commands or gaps.
7. Whether journaling is required.
8. Which quality convergence triggers apply.
9. Any conflicts or blockers before implementation.
10. The smallest safe next step.
```

## Common Recipes

### Plan A Normal Implementation

Load:

- Minimum profile.
- `ARCHITECTURE_AND_CODE_QUALITY.md`.
- `QUALITY_GATES.md`.
- `TEMPLATES.md`.

Then produce:

- Objective.
- Scope and non-goals.
- Impacted surface.
- Approach.
- Validation.
- Rollback or fallback.

### Debug A Failure

Load:

- Debugging profile.
- Reproducer, logs, payloads, failing command output, environment docs, and relevant source files.

Then:

1. Capture the exact symptom.
2. Reproduce when feasible.
3. State expected versus actual behavior.
4. Form one to three evidence-backed hypotheses.
5. Test the cheapest discriminating hypothesis first.
6. Patch only after root cause is supported.
7. Re-run the reproducer and one nearby regression check.

### Review A PR Or Diff

Load:

- Review and PR profile.
- Actual diff.
- Changed files.
- Source-of-truth docs.
- Relevant tests and validation output.

Output:

- Findings first, ordered by severity.
- File and line references where possible.
- Open questions.
- Operator validation reviewed, kept out of PR surfaces.
- Residual risk.

### Prepare A PR Body

Use `REVIEW_AND_PR_FRAMEWORK.md` and the PR template in `TEMPLATES.md`.

Base the PR body on:

- Real diff.
- Changed files.
- The user-visible value of the change.
- A linked ticket only when one applies.

The PR body must contain only:

- `Summary`: what was done.
- `Changes and value`: specific, non-repetitive details about what changed,
  why, and what value it adds to the app.
- `Ticket`: ticket reference, omitted when no ticket applies.

Keep the PR body free of operator-log sections. Do not include `Approach`,
`Validation`, `Deployment Notes`, `Risks`, `Follow-ups`, `Checklist`,
`Rollback`, `Residual Risk`, `Testing`, command-by-command pass lists,
board-access caveats, AI attribution, or generated-by signatures.

### Run Ecosystem Terraform

Use `skillsets/ecosystem-terraform/` when the requested output is bigger than one implementation plan.

Claude Code commands:

- `/roadmap-terraform <business prompt, docs, designs, board targets>`
- `/tech-terraform <stack, repo, infra, quality gates, CI/CD, PR checks, dev workflow prompt>`
- `/assess-then-harden <project path, external docs/tickets/designs, hardening target>`

Load:

- Ecosystem Terraform profile.
- `ECOSYSTEM_TERRAFORM_GUIDE.md` for command selection and prompt samples.
- The relevant command file.
- `TEMPLATES.md` when a roadmap, QA matrix, quality-gate matrix, ticket set, or final report is needed.
- Source evidence named by the user.

Then:

1. Verify required capabilities and ask before external mutations.
2. Ask targeted questions when missing answers affect scope, governance, quality gates, cloud/secret authority, or sub-agent swarming.
3. Inspect current source evidence before creating new artifacts.
4. Prefer updating existing roadmaps, boards, docs, and tickets over duplicates.
5. For tech terraform, assess and scaffold local validations, CI/CD checks, PR checks, security scans, runtime checks, and AI developer workstream gates.
6. Produce PR-sized tickets plus a business-logic QA matrix or quality-gate matrix.
7. Report created, updated, proposed, blocked, skipped, and not-run work separately.

### Run UX Design Agent

Use `skillsets/ux-design-agent/` when the request is a Figma-first UX design workflow, personal designer agent setup, layout creation, design-system setup, design-token creation or import, component-library guidance, or design-to-code handoff.

Claude Code command:

- `/ux-design-agent <product prompt, Figma link, repo path, design-system goal>`

Load:

- UX Design Agent profile.
- `skillsets/ux-design-agent/README.md`.
- `skillsets/ux-design-agent/references/output-contract.md`.
- The relevant Codex skill or Claude Code command file.
- Figma files, Figma libraries, repo/design-system evidence, screenshots, brand guidelines, and product docs named by the user.

Then:

1. Verify Figma MCP/tool access, Figma edit permission, repo access, component-library status, and Claude Design availability when using Claude.
2. Detect whether the target is a new project, an existing project without a system, an existing project with a system, or an external design system import.
3. Ask focused UX questions with recommended defaults and non-technical explanations when useful.
4. Decide whether to create a lightweight design system and token set or import an existing system before writing durable artifacts.
5. Suggest shadcn/ui or another component library only after checking project fit.
6. Use Figma annotations for tokens, components, responsive behavior, states, accessibility, open questions, and implementation notes.
7. Report completed, proposed, blocked, skipped, and unverified design and repo work separately.

### Run UI/UX Pro Max Research

Use `skillsets/ux-design-intelligence/shared/ui-ux-pro-max/` as the evidence layer for focused UI patterns, accessibility, product-specific UX, typography, color, charts, icons, or stack guidance. Invoke `$ui-ux-pro-max`, use its local search helper with narrow queries, and treat the active product's brand, tokens, components, and signed-off designs as authoritative. Do not persist generated design-system output or replace an existing system without explicit approval.

### Refresh The Codex Skill Index

Use this whenever Codex skills or plugins are installed, updated, removed, or made explicit-only.

Load:

- Skill Library Router profile.
- Current `<CODEX_HOME>` or `~/.codex` skill/plugin inventory.

Then:

1. Install or update `skill-library-router` first if it is missing.
2. Run `node <CODEX_HOME>/skills/skill-library-router/scripts/refresh-skill-index.cjs`.
3. Run the same command with `--check`.
4. Confirm `references/skill-index.json`, `references/skill-index.md`, and `references/applied-policy-summary.json` exist under the installed router skill.
5. Report total skills, implicit skills, explicit-only skills, policy changes, blocked writes, and any stale index state.
6. Do not disable skills to save context; keep them explicit-only and router-accessible.

### Install A Tool Adapter

1. Choose the adapter from `AI_TOOL_ADAPTERS.md`.
2. Copy the adapter to the target tool path.
3. Update framework imports to match the target repo path.
4. Replace placeholders.
5. Run the first-session verification prompt.

### Create Or Update A Skill

Use:

- `SKILLS_CATALOG.md`.
- `CONTINUOUS_SKILL_LEARNING.md`.
- Skill template from `TEMPLATES.md`.
- Skill Library Router profile when the target runtime is Codex.

Keep skills:

- Concrete.
- Small.
- Trigger-based.
- Ordered.
- Free of closed-scope details.
- Non-overlapping with existing skills.

For Codex skill changes, refresh the Skill Library Router index before closing the task, or report the sandbox or permission blocker that prevented the refresh.

## Maintenance

After changing this framework, run the strongest practical docs-only checks.

Recommended checks:

```text
rg --files
rg -n "docs/agent-framework|AI_BOOTSTRAP.md|FRAMEWORK_MANIFEST.md|CONFIG_KIT_AI_PROMPT.md" .
rg -n "skill-library-router|skill-index|SKILL_LIBRARY_ROUTER_IMPORT_PROMPT" .
rg -n "CONTEXT_ACCELERATION.md|skillsets/context-acceleration" .
git diff --check
```

Also check:

- Required files listed in `FRAMEWORK_MANIFEST.md` still exist.
- Adapter paths are accurate for the documented install layout.
- Shared files do not contain secrets, private URLs, private account identifiers, or repo-specific facts.
- Markdown remains readable.
- Codex skill-library routing docs still say skills are explicit-only/router-accessible, not disabled.
- Placeholder text is intentional in templates and adapters.
- Any distributable archive is rebuilt if it is being used.

## Distribution

The tracked repository is the source of truth.

When distributing the framework:

1. Prefer copying the tracked files directly.
2. If using an archive, build it from the current working tree.
3. Include the root framework files and `adapters/`.
4. Exclude `.git/`, local journals, temporary files, credentials, and private overlays.
5. After creating an archive, list its contents and verify it includes the current README and manifest.

`FRAMEWORK_MANIFEST.md` references `config-kit.zip` as the conventional distributable archive name. Some older checkouts track `Archive.zip`. Treat archives as generated distribution output unless your repo intentionally tracks one, and do not leave the active archive stale after framework changes.

## Shareability And Security Checklist

Before publishing, copying, or attaching this kit:

- [ ] No secrets or credentials.
- [ ] No private URLs.
- [ ] No private account identifiers.
- [ ] No non-public repository names.
- [ ] No internal roadmap or delivery facts.
- [ ] No organization-specific domain examples.
- [ ] Placeholder text remains only where a target repo must fill local details.
- [ ] Adapters point to the correct framework path for the target repo.
- [ ] The manifest file inventory matches the files being distributed.
- [ ] The receiving AI can report loaded files and missing capability gaps.

## Troubleshooting

### The AI Starts Coding Before Loading The Kit

Paste `CONFIG_KIT_AI_PROMPT.md` first and ask the AI to report loaded files, missing files, capability map, quality gates, and the smallest safe next step before implementation.

### The AI Cannot Read Repository Files

Use paste mode:

1. Paste `CONFIG_KIT_AI_PROMPT.md`.
2. Paste `AI_BOOTSTRAP.md`.
3. Paste `FRAMEWORK_MANIFEST.md`.
4. Paste only the task-relevant files.

### The AI Claims It Can Delegate But The Tool Cannot

Require a harness capability record. If delegation is unavailable, the AI should keep the same lifecycle locally and report the limitation.

### Adapter Imports Point To Missing Paths

The adapters assume `docs/agent-framework/` in the target repo. Update imports when the framework lives somewhere else.

### A Repo Instruction Conflicts With The Framework

Repo-local rules control local architecture, validation, data, security, release, and workflow details. Ask a direct question before implementing if the conflict changes behavior, scope, security, data handling, validation, or release.

### The README And Manifest Disagree

Treat `FRAMEWORK_MANIFEST.md` as the inventory and readiness contract. Update the README and manifest together when file inventory, load profiles, or adoption readiness rules change.

## Glossary

| Term | Meaning |
| --- | --- |
| Agent framework | This full set of shared instruction, routing, validation, and adoption files. |
| Bootstrap | The first instructions an AI reads before substantial work. |
| Manifest | The file inventory, load profile, capability record, and readiness contract. |
| Adapter | A short tool-specific file that points an AI tool at the shared framework. |
| Harness | The active tool environment and routing layer around the AI: files, shell, validation, sub-agents, models, cache, external tools, browser checks, and journals. |
| Master thread | The main AI conversation that owns user intent, architecture, escalation, integration, and final validation truth. |
| Delegated agent | A bounded helper agent or model assigned a narrow read-only, implementation, or validation task. |
| Quality gate | A validation requirement tied to the work type and risk level. |
| Quality convergence | A measured iteration loop for raising work quality with evidence. |
| Closed-scope detail | Sensitive, private, domain-specific, or organization-specific information that does not belong in the shared framework. |

## Minimal Bootstrap Text

When space is limited, use:

```text
Read CONFIG_KIT_AI_PROMPT.md if available. Then read AI_BOOTSTRAP.md and FRAMEWORK_MANIFEST.md first. Load the framework files relevant to the task. If you cannot access them, ask for them before substantial implementation. Analyze before acting, plan before editing, map the impacted surface, verify available harness capabilities, preserve repo-local rules over generic defaults, validate before completion, and report passed, failed, blocked, skipped, and not-run checks separately.
```
