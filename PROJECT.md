# Project: bro-skills Architecture & Comprehensive Audit

## Architecture
- **Source Package**: `bro_skills` (Python CLI and agent orchestration toolkit)
- **Agent Ecosystem**: `.agents/skills/` (60 domain skills), `.agents/workflows/` (45 SDLC workflows)
- **Target Architecture**:
  - Modularized Python library with clean SRP separation, zero embedded Markdown string duplication, hierarchical exceptions (`exceptions.py`), and PEP 561 `py.typed`.
  - Reconciled UI design system (3-tier presets: Anti-glare token foundation -> UI Controller -> Mutually exclusive presets: Brutalist, Minimalist, High-End, Stitch).
  - Streamlined Token Economy: Single Source of Truth (SSOT) reducing baseline turn-0 prompt overhead by ~4,200 tokens/turn.
  - Autonomous Multi-Agent Dev Loop: Hierarchical 4-tier / 8-specialist roles architecture with automated test generation, isolated Docker QA runner, Review Triad, and self-healing closed-loop feedback.

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| F1.1 | Quantitative God Modules & Complexity Audit | In-depth analysis of `cli.py` (1,401 lines, CC 83), `scanner.py` (1,220 lines, CC 64), `generator.py` (1,019 lines, CC 34). | M1 | Survey R1 |
| F1.2 | Architectural Defect & Code Smell Catalog | Detailed citation and root causes of [BUG-ARCH-01] to [06] and [SMELL-01] to [03]. | M1 | Survey R1 |
| F1.3 | Type Annotation & Static Safety Analysis | Audit of 234 functions (only 9.4% return types) and PEP 484/561 roadmap. | M1 | Survey R1 |
| F1.4 | Exception Handling Hierarchy Design | Elimination of 34 generic/swallowed excepts; architecture of `bro_skills.exceptions` tree. | M1 | Survey R1 |
| F1.5 | Dual-Source of Truth Decoupling | Decoupling 5,319 lines of embedded Markdown strings via `importlib.resources` with backward-compatible adapters. | M1 | Survey R1 |
| F1.6 | Zero-Regression Refactoring Plan | Phased 5-stage refactoring roadmap preserving all 91 existing unit tests with CLI test coverage expansion. | M1 | Survey R1 |
| F2.1 | Skills Inventory & Capabilities Gap Matrix | Full audit of 60 skills, identifying 5 core software engineering gaps (CI/CD, Profiling, Chaos, DB Sharding, Tracing). | M2 | Survey R2 |
| F2.2 | Workflows Health Audit & Remediation | Audit of 45 workflows, identifying stubs and broken references (`speckit.3d`, `speckit.gamedev`, `speckit.orchestrate`). | M2 | Survey R2 |
| F2.3 | UI Skills Conflict Resolution Architecture | 3-tier preset architecture resolving 7 contradictory dimensions among 7 UI skills while enforcing Anti-Glare. | M2 | Survey R2 |
| F2.4 | Token Economy Optimization | Measuring 10,342 chars duplicate rules (~4.4k tokens/turn waste); SSOT lean baseline turn-0 design. | M2 | Survey R2 |
| F3.1 | 4-Tier / 8-Specialist Roles Architecture | Hierarchical loop structure: Lead Orchestrator, System Architect, Implementers, Auto-Test Gen, Docker QA, Review Triad. | M3 | Survey R3 |
| F3.2 | 5-Tier Error Interception & Self-Healing Loop | Automated capture, structured feedback payload, AST flip-flop detection, circuit breaker (max 3 loops). | M3 | Survey R3 |
| F3.3 | Architectural Sequence & State Diagrams | Complete Mermaid diagrams for autonomous development lifecycle and error recovery states. | M3 | Survey R3 |
| F3.4 | Formal Data Contracts & JSON Schemas | Formal schemas: TaskDAGSchema, DockerExecutionReportSchema, StructuredFeedbackTicketSchema, TriadReviewScorecardSchema. | M3 | Survey R3 |
| F3.5 | Skill Technical Specification & Context Guard | Blueprint for `.agents/skills/speckit.auto-loop/` and context protection (micro-context isolation, diff-only review). | M3 | Survey R3 |
| F4.1 | Phased Implementation Roadmap | Actionable P0 Hotfix, P1 Clean Code Refactor, P2 Autonomous Loop Deployment breakdown. | M4 | Synthesis |
| F4.2 | Objective Verification & Acceptance Criteria Matrix | Comprehensive verification checklist and evidence mapping ready for Sentinel Victory Audit. | M4 | Synthesis |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Clean Code Audit & Refactoring Plan | Features F1.1 - F1.6 -> `R1_CLEAN_CODE_AUDIT.md` | Survey R1 | DONE |
| M2 | Skills & Workflows Gap Analysis & Token Economy | Features F2.1 - F2.4 -> `R2_SKILLS_WORKFLOWS_AUDIT.md` | Survey R2 | DONE |
| M3 | Autonomous Multi-Agent Dev Loop Blueprint | Features F3.1 - F3.5 -> `R3_AUTONOMOUS_LOOP_BLUEPRINT.md` | Survey R3 | DONE |
| M4 | Master Roadmap & Acceptance Deliverables | Features F4.1 - F4.2 -> `MASTER_ROADMAP_AND_DELIVERABLES.md` | M1, M2, M3 | DONE |

## Interface Contracts
### Deliverables Interoperability Contract
- All generated reports must be stored under project root (`f:/wedabro/bro-skills/`) or designated `.agents/` deliverable folders.
- Cross-references between R1, R2, and R3 must be exact and aligned with survey findings.
- Data contracts in M3 must be consumable by both Python CLI and Antigravity subagent environments.

## Code Layout
- `.agents/orchestrator_1/`: Orchestrator state, plan, briefing, progress, gate statuses.
- `.agents/worker_m1/`, `.agents/worker_m2/`, `.agents/worker_m3/`, `.agents/worker_m4/`: Dedicated subagent working folders.
- Project root deliverables:
  - `f:/wedabro/bro-skills/R1_CLEAN_CODE_AUDIT.md`
  - `f:/wedabro/bro-skills/R2_SKILLS_WORKFLOWS_AUDIT.md`
  - `f:/wedabro/bro-skills/R3_AUTONOMOUS_LOOP_BLUEPRINT.md`
  - `f:/wedabro/bro-skills/MASTER_ROADMAP_AND_DELIVERABLES.md`
