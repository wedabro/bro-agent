# Getting Started with bro-skills

`bro-skills` is a specialized AI Agent development kit and scaffolding engine compatible with all major AI coding environments (**Antigravity, Cursor, Windsurf, Claude Code, Roo Code, Trae, Qoder, OpenCode, Kiro, VS Code Copilot**).

## Quick Start

### 1. Initialize a Project

```bash
# Interactive setup
bro-skills init

# Or specify project name and archetype directly
bro-skills init --name "My SaaS App" --type web_saas
```

### 2. Available Project Archetypes

| Project Type (`--type`) | Purpose & Architecture |
|---|---|
| `web_public` | Public Web (B2C Landing, Blog, E-commerce with SEO, GEO, Content) |
| `web_landing` | Event Landing Page & High-Visual Showcase ($150k+ Agency Visuals, 3D Motion, Ultra SEO/GEO) |
| `web_saas` | Web SaaS / Admin Portal (B2B Dashboard, Portal, IAM Auth, Data Schema — No SEO) |
| `fullstack` | Full-stack Web & API (Frontend + Backend + DB + DevOps) |
| `wordpress` | WordPress Development (Themes & Gutenberg Plugins, Interactivity API, SEO, Content) |
| `microservices` | High-Load & Microservices (SRE OpenTelemetry Tracing, Event/Realtime Queues, High-Perf DB) |
| `desktop_cli` | Desktop WebApp / CLI Tool (Electron, Tauri, CLI — No SEO) |
| `mobile_app` | Mobile App iOS / Android (Mobile Dev, Mobile UI/UX, ASO Discovery — No Web SEO) |
| `game` | Game Development (Unity/Unreal/Godot/Phaser — GDD, Game UI/UX, Audio, Save, Steam/ASO) |
| `simple_script` | Simple Script & Automation (Ultra-lightweight 6 skills, No Docker, No heavy SDLC) |
| `custom_infra` | Custom Infrastructure (Preserves existing repo infra, soft rules) |

### 3. Re-init, Orphan Cleanup & Safety Backups

When re-running `bro-skills init` to switch project types:
- **Orphan Cleanup**: Redundant skills and workflows from the old project type are automatically cleaned up.
- **Safety Backup**: All cleaned files and overwritten templates are automatically snapshotted under `.agents/.backup/<timestamp>/`.
- **Customization Preservation**: Custom user edits in `SKILL.md`, `constitution.md`, or schema files are preserved (`🔒 Preserved`) unless `--force` is explicitly used.

## Core Spec-Driven Development Workflow

Follow the 7-step SDLC pipeline:
```
/01-speckit.constitution → /02-speckit.specify → /03-speckit.clarify → /04-speckit.plan → /05-speckit.tasks → /07-speckit.implement → /08-speckit.checker & /09-speckit.tester
```
Or run the full prep pipeline in one command:
```bash
/00-speckit.all "Describe your feature..."
```

### Context-Aware Loading

Don't load all skills at once — it wastes context. Load skills relevant to the current task:

- Working on UI? Load `frontend-ui-engineering`
- Debugging? Load `debugging-and-error-recovery`
- Setting up CI? Load `ci-cd-and-automation`

## Skill Anatomy

Every skill follows the same structure:

```
YAML frontmatter (name, description)
├── Overview — What this skill does
├── When to Use — Triggers and conditions
├── Core Process — Step-by-step workflow
├── Examples — Code samples and patterns
├── Common Rationalizations — Excuses and rebuttals
├── Red Flags — Signs the skill is being violated
└── Verification — Exit criteria checklist
```

See [skill-anatomy.md](skill-anatomy.md) for the full specification.

## Using Agents

The `agents/` directory contains pre-configured agent personas:

| Agent | Purpose |
|-------|---------|
| `code-reviewer.md` | Five-axis code review |
| `test-engineer.md` | Test strategy and writing |
| `security-auditor.md` | Vulnerability detection |

Load an agent definition when you need specialized review. For example, ask your coding agent to "review this change using the code-reviewer agent persona" and provide the agent definition.

## Using Commands

The `.claude/commands/` directory contains slash commands for Claude Code:

| Command | Skill Invoked |
|---------|---------------|
| `/spec` | spec-driven-development |
| `/plan` | planning-and-task-breakdown |
| `/build` | incremental-implementation + test-driven-development |
| `/test` | test-driven-development |
| `/review` | code-review-and-quality |
| `/ship` | shipping-and-launch |

## Using References

The `references/` directory contains supplementary checklists:

| Reference | Use With |
|-----------|----------|
| `testing-patterns.md` | test-driven-development |
| `performance-checklist.md` | performance-optimization |
| `security-checklist.md` | security-and-hardening |
| `accessibility-checklist.md` | frontend-ui-engineering |

Load a reference when you need detailed patterns beyond what the skill covers.

## Spec and task artifacts

The `/spec` and `/plan` commands create working artifacts (`SPEC.md`, `tasks/plan.md`, `tasks/todo.md`). Treat them as **living documents** while the work is in progress:

- Keep them in version control during development so the human and the agent have a shared source of truth.
- Update them when scope or decisions change.
- If your repo doesn’t want these files long‑term, delete them before merge or add the folder to `.gitignore` — the workflow doesn’t require them to be permanent.

## Tips

1. **Start with spec-driven-development** for any non-trivial work
2. **Always load test-driven-development** when writing code
3. **Don't skip verification steps** — they're the whole point
4. **Load skills selectively** — more context isn't always better
5. **Use the agents for review** — different perspectives catch different issues