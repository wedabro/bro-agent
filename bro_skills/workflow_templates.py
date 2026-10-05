"""
Workflow Templates - Detailed content for 31 workflows.
Each workflow has: Pre-conditions, Steps with gate checks, Success criteria.
"""


def wf_00_all():
    return r"""
---
description: Full Pipeline (Brainstorm → Specify → Clarify → Plan → Tasks → Analyze)
---

# 🚀 Full Pipeline

## Steps

0. **Brainstorm & Align** — Discuss and clarify requirements with the User, propose solution alternatives (with pros/cons), and get final confirmation.
1. **@speckit.map** — (IF old project) Scans the structure and understands the current codebase.
   - Output: `.agents/codebase/` docs.

2. **@speckit.specify** — Generates spec.md from feature description.
   - Output: `.agents/specs/[feature]/spec.md`.

3. **@speckit.clarify** — Resolve ambiguity and close User Scenarios.

4. **@speckit.roadmap** — Updated `.agents/ROADMAP.md` with new Phase/Milestone.

5. **@speckit.plan** — Create architecture (Goal-Backward).
   - Output: `plan.md`, `contracts/` (Data contracts, Types, DB Schema).

6. **@speckit.tasks** — Breakdown to atomic tasks (Task Anatomy - 15-Minute Rule).
   - Output: `tasks.md` (Gồm danh sách `- [ ] TASK-xxx` có tag rõ ràng để Antigravity thi công).

7. **@speckit.analyze** — 360 degree consistency check.

## Success Criteria
- ✅ Thư mục `.agents/specs/[feature]/` có đầy đủ: `spec.md`, `plan.md`, `contracts/`, `tasks.md`.
- ✅ Không vi phạm Hiến pháp (`constitution.md`).

## 🛑 Execution Boundary (HARD STOP — ĐIỂM DỪNG BẮT BUỘC)
- **DỪNG LẠI NGAY TẠI ĐÂY**: Sau khi hoàn tất Step 7 (`@speckit.analyze`) và tạo xong `tasks.md`, Agent **BẮT BUỘC DỪNG LẠI HOÀN TOÀN**.
- **CẤM TỰ Ý CODE**: Tuyệt đối **KHÔNG** tự động chuyển sang `/07-speckit.implement` và **KHÔNG** viết bất kỳ mã nguồn triển khai nào.
- **Bàn giao**: Thông báo cho người dùng rằng bộ Spec, Contracts và Tasks đã sẵn sàng, và hướng dẫn người dùng mở Antigravity gõ lệnh `/07-speckit.implement` để Senior Coder bắt đầu thi công.
"""


def wf_01_constitution():
    return r"""
---
description: Establish/update Constitution (Source of Law)
---

# 📜 Constitution Setup

## Pre-conditions
- `.agents/` directory already exists (run `bro-skills init` first)

## Steps

1. **@speckit.constitution** — Collect information from developers:
   - Tech stack (language, framework, DB)
   - Docker port configuration
   - Coding principles (VD: No hardcode, Docker-first)
   - Security requirements
2. Create/update `.agents/memory/constitution.md`
3. Validate: Each section has ≥1 specific rule

## Success Criteria
- ✅ `constitution.md` exists with ≥4 sections
- ✅ Each rule is testable (not generic)
"""


def wf_02_specify():
    return r"""
---
description: Create Feature Specification (spec.md)
---

# 📝 Feature Specification

## Pre-conditions
- `.agents/memory/constitution.md` exists
- **Brainstorm & Align session is completed and confirmed by the User**

## Steps

1. Brainstorm with the User to clarify requirements, propose solutions, and get final alignment
2. Developers describe features in natural language (or output of brainstorm is used)
3. **@speckit.specify** — Parse description → create standardized spec.md
4. Review output: spec.md must have Overview, User Scenarios, Requirements, Success Criteria

## Success Criteria
- ✅ spec.md has ≥1 User Scenario
- ✅ Each scenario has Actor + Action + Value
- ✅ Success Criteria is testable
"""


def wf_03_clarify():
    return r"""
---
description: Resolve ambiguity in Specification
---

# 🔍 Ambiguity Resolution

## Pre-conditions
- `.agents/specs/[feature]/spec.md` exists

## Steps

1. **@speckit.clarify** — Scan spec.md for ambiguity
2. Ask the developer up to 3 CRITICAL questions (table A/B/C options)
3. Auto-fix only behavior-neutral MINOR issues such as typos or inconsistent
   requirement IDs. Present missing limits/defaults as assumptions or questions.
4. Update spec.md with `[CLARIFIED]` markers

## Success Criteria
- ✅ No more vague language in spec.md
- ✅ All boundary conditions defined
"""


def wf_04_plan():
    return r"""
---
description: Create Technical Plan (plan.md)
---

# 🏗️ Technical Planning

## Steps

1. **@speckit.plan** — Switch spec (WHAT) → plan (HOW):
   - Phase 0: Research unknowns.
   - Phase 1: Data model.
   - Phase 2: API contracts.
   - Phase 3: Architecture.
   - Phase 4: **Must-Haves (Goal-Backward)**.
2. **GATE**: Compare plan vs constitution.
"""


def wf_05_tasks():
    return r"""
---
description: Create Task Breakdown (tasks.md)
---

# 📋 Task Breakdown

## Pre-conditions
- `.agents/specs/[feature]/plan.md` exists
- `.agents/specs/[feature]/spec.md` exists

## Steps

1. **@speckit.tasks** — Breakdown plan → atomic tasks
2. Verify:
   - Each task ≤15 minutes
   - Each task has a file path
   - Dependency ordering is correct
   - Phase structure is correct (Setup → Foundation → Features → Polish)

## Success Criteria
- ✅ tasks.md has ≥1 phases
- ✅ Each task format: `- [ ] T001 [P] [USx] Description affecting path/file`
- ✅ No task affects >3 files
"""


def wf_06_analyze():
    return r"""
---
description: Analyze consistency between artifacts
---

# 🔬 Consistency Analysis

## Pre-conditions
- spec.md, plan.md, tasks.md exist

## Steps

1. **@speckit.analyze** — Cross-check 3 artifacts:
   - Each User Scenario → has tasks?
   - Each data model → has tasks?
   - Conflicts between plan and constitution?
2. Output: Gap Analysis table + Coverage Score

## Success Criteria
- ✅ Coverage Score ≥ 90%
- ✅ No CRITICAL gaps
"""


def wf_07_implement():
    return r"""
---
description: Deploy code according to tasks (Anti-Regression)
---

# 🛠️ Implementation (Senior Coder Execution)

Workflow này dành cho **Antigravity (Tier 2 - Senior Coder)** tự động tiếp nhận và thực thi các tasks do Tech Lead (ChatGPT/Claude) tạo ra.

## Pre-conditions
- Thư mục `.agents/specs/[feature]/` đã có đầy đủ `tasks.md`, `plan.md`, `spec.md` và `contracts/`.

## Steps

1. **Tự động Định vị Feature**:
   - Nếu có tham số `[feature]`: Mở trực tiếp `.agents/specs/[feature]/`.
   - Nếu không có tham số: Tự động quét thư mục `.agents/specs/` và chọn feature mới nhất hoặc đang có tasks chưa hoàn thành (`- [ ]`).

2. **Đọc Hợp đồng & Chuẩn bị**:
   - Đọc kỹ `plan.md` và các contracts trong `contracts/` để nắm vững Data Types, Schemas, API endpoints.
   - Tuyệt đối tuân thủ contracts, không tự ý sửa đổi.

3. **Thực thi từng Task tuần tự (`- [ ]` trong `tasks.md`)**:
   - Tuân thủ quy tắc **15-Minute Rule** (mỗi task chỉ sửa ≤ 3 files).
   - Viết mã nguồn hoàn chỉnh, sạch, tối ưu (không để lại TODO / placeholder).
   - Chạy và kiểm tra trong Docker container (`docker compose up -d` hoặc `docker compose run`).
   - Đánh dấu hoàn thành `- [x]` vào `tasks.md`.
   - Tạo Atomic Git Commit ngay sau mỗi task theo chuẩn Conventional Commits (ví dụ: `feat(scope): implement component`).

4. **Tổng kết & Bàn giao**:
   - Xuất file `.agents/specs/[feature]/walkthrough.md` tóm tắt:
     * Danh sách các file đã tạo/chỉnh sửa.
     * Kết quả và bằng chứng test local.
   - Bàn giao lại để Tech Lead / QA kiểm tra.

## Guard Rails
- TUYỆT ĐỐI KHÔNG tự ý kích hoạt hoặc gợi ý lệnh `/goal`.
- Đóng task tuần tự sau khi hoàn thành.
"""


def wf_08_checker():
    return r"""
---
description: Run Static Analysis
---

# 🔍 Static Analysis

## Pre-conditions
- Implemented code (≥1 task completed)

## Steps

1. **@speckit.checker** discovers the project language, package manager,
   configured scripts, containerization, services, and framework.
2. Build an applicability table for compile/type, lint, container,
   configuration/security, and stack-specific integrity checks.
3. Run every applicable repository-defined command in the runtime required by
   the constitution. Mark unavailable checks `N/A` with a reason.
4. Report every finding with a specific file and line while redacting secrets.
5. Write `.agents/memory/checker-report.md`.

## Success Criteria
- ✅ Every applicable compile/type/lint check passes
- ✅ Container checks pass, or are explicitly `N/A` for a non-container project
- ✅ 0 issues CRITICAL (🔴)
- ✅ Report file existence
- ❌ If there are any 🔴 CRITICAL → BLOCK deploy
"""


def wf_09_tester():
    return r"""
---
description: Run Tests & Coverage
---

# 🧪 Testing & Coverage

## Pre-conditions
- Implemented code

## Steps

1. **@speckit.tester** — Create test plan → write tests → run → report
2. Target: Coverage ≥ 80%

## Success Criteria
- ✅ All tests pass
- ✅ Coverage ≥ 80%
- ✅ test-report.md exists
"""


def wf_10_reviewer():
    return r"""
---
description: Code Review
---

# 👀 Code Review

## Pre-conditions
- Code implemented + tests passed

## Steps

1. **@speckit.reviewer** — Review code:
   - Spec compliance, error handling, security, performance
2. Verdict: APPROVE or REQUEST CHANGES

## Success Criteria
- ✅ Verdict: APPROVE
- ✅ All CRITICAL findings have been fixed
"""


def wf_11_validate():
    return r"""
---
description: Validate Implementation vs Spec
---

# ✅ Final Validation

## Pre-conditions

- All tasks completed, tests passed, review approved

## Steps

1. **@speckit.validate** checks task completion and maps success criteria to
   concrete evidence.
2. Discover the project stack, configured commands, containerization, runtime,
   services, and health checks.
3. Run every applicable build, type, lint, and test command in the runtime
   required by the constitution.
4. Start and inspect the runtime only when the project defines one. Read
   service names, compose files, ports, and health endpoints from project
   configuration rather than assuming a topology.
5. Mark non-applicable checks `N/A` with a reason and block on any failed
   applicable check.
6. Verify constitutional compliance and write
   `.agents/memory/validation-report.md`.

## Success Criteria

- ✅ Verdict: READY FOR DEPLOY
- ❌ If any applicable step fails → BLOCKED (not deployed)
"""


def wf_12_seo():
    return r"""
---
description: Technical SEO Audit & Optimization
---

# 🔍 SEO Audit

## Pre-conditions
- Public pages implemented
- `.agents/knowledge_base/seo_standards.md` exists

## Steps

1. **@speckit.seo** — Audit:
   - Meta tags, headings, canonical, structured data
   - Core Web Vitals, crawlability
2. Output: Score 0-100 + issues list
3. If score < 80 → fix issues → re-audit

## Success Criteria
- ✅ SEO Score ≥ 80
- ✅ 0 CRITICAL issues
"""


def wf_13_geo():
    return r"""
---
description: GEO - Optimized for AI Search (ChatGPT, Gemini, Perplexity)
---

# 🤖 GEO Audit

## Pre-conditions
- SEO Audit passed (score ≥ 80)

## Steps

1. **@speckit.geo** — Audit:
   - AI crawlability (llms.txt, SSR, JSON-LD)
   - E-E-A-T compliance
   - Content format, topic authority
2. Output: GEO report

## Success Criteria
- ✅ llms.txt exists
- ✅ JSON-LD for all content pages
- ✅ E-E-A-T signals present
"""


def wf_identity():
    return r"""
---
description: Create/update Master Identity for AI Agent
---

# 🆔 Identity Setup

## Pre-conditions
- `.agents/project.json` exists (run `bro-skills init` first)
- `.agents/memory/constitution.md` exists (recommended)

## Steps

1. **@speckit.identity** — Collect information:
   - Read `project.json` → project type, name
   - Read `constitution.md` → tech stack, principles
   - Scan codebase → existing patterns, conventions
2. Create/update `.agents/identity/master-identity.md` :
   - Persona + Core Capabilities
   - Soul (Core Beliefs): "bro-skills First", "Docker is the Law"
   - Project Context (auto-detected)
3. If `web_public` / `fullstack` → add SEO & GEO Awareness section

## Success Criteria
- ✅ `master-identity.md` exists
- ✅ Persona closely tied to the project domain (not generic)
- ✅ Core Beliefs includes mandatory items
"""


def wf_devops():
    return r"""
---
description: Docker Infrastructure & Port Allocation (ENV-first)
---

# 🐳 DevOps Infrastructure Setup

## Pre-conditions
- `.agents/memory/constitution.md` exists
- Docker Desktop (local) or Docker Engine (server) installed

## Steps

// turbo-all

### Step 1: Determine Environment
- Detect environment: **local** / **staging** / **beta** / **production**
- Read `constitution.md` → port configuration

### Step 2: Port Allocation (ENV-first) ⭐

**Port Rules — ALWAYS configure via ENV:**
- Port MUST be declared in `.env` (local) or server ENV (prod)
- `docker-compose.yml` reads port from ENV vars ( `${PUBLIC_PORT}` , `${ADMIN_PORT}` , `${API_PORT}` )
- DO NOT hard-code port number in any file
- **CRITICAL**: If `.env` or system environment already has port variables defined (e.g., `PUBLIC_PORT`, `ADMIN_PORT`, `API_PORT` or equivalents), **ABSOLUTELY SKIP** port scanning/assignment and **NEVER** overwrite the existing port configuration.

**Port scanning rules according to environment:**

| Environment | Existing Ports in .env? | Docker running? | Act |
|---|---|---|---|
| **Any** | ✅ Yes | Any | **SKIP** scan — use existing ports, **DO NOT** overwrite |
| **Local** | ❌ No | ❌ No (first time) | Scan available ports with socket/helper → select 3 consecutive empty ports |
| **Local** | ❌ No | ✅ Already running | **SKIP** scan — use current ports from docker/containers |
| **Staging/Beta/Prod** | ❌ No | Any | **ALWAYS** initial scan for configuration → write to `.env` |

**Check Docker is running (Local):**
```bash
docker compose ps --format json 2>$null
# If there are containers → Docker is already running → SKIP port scan
# If empty/error → Docker is not running → RUN port scan
```

**Port scan when needed:**
```text
Scan TCP bind availability on 127.0.0.1 for available ports.
```
- Pattern: Public FE `N` → Admin FE `N+1` → Backend API `N+2`
- Always write in `.env` :
  ```env
  PUBLIC_PORT=3000
  ADMIN_PORT=3001
  API_PORT=8000
  ```

### Step 3: Docker Compose (Local)
- Create/update `docker-compose.yml` :
  - Ports read from required ENV variables:
    `"${PUBLIC_PORT}:${WEB_CONTAINER_PORT}"`
  - Volume mounts cho hot-reload
  - Named volumes cho `node_modules`
  - Health checks for each service

### Step 4: Docker Compose (Production/Staging/Beta)
- Create/update the project-configured production and staging Compose files:
  - Multi-stage builds (builder → runner)
  - `USER node` or `USER appuser` (DO NOT run as root)
  - Remove devDependencies in the final image
  - Alpine/Slim base images
  - Ports read from ENV (NO hard-code)

### Step 5: Security Checklist
- `.dockerignore`: block `.env`, `.git`, `node_modules`
- DO NOT hard-code secrets in Dockerfile
- Only EXPOSE ports are needed

### Step 6: Documentation
- Update `.agents/knowledge_base/infrastructure.md`
- Update `.env.example` with all port vars

## Success Criteria
- ✅ Ports configured via ENV (no hard-code)
- ✅ `docker-compose.yml` works locally
- ✅ `docker-compose.prod.yml` complies with security checklist
- ✅ `.dockerignore` exists and is complete
- ✅ `.env.example` document all port vars
- ✅ `infrastructure.md` updated

## 🚫 Guard Rails
- Flexibly configure ports via environment variables (.env) to avoid conflicts
- DO NOT hard-code port number — ALWAYS ENV vars
- DO NOT run `docker compose down -v` on production
- DO NOT hard-code credentials into the Dockerfile
- DO NOT scan ports when Docker local is already running
"""


def wf_prepare():
    return r"""
---
description: Prep Pipeline (Specify → Clarify → Plan → Tasks → Analyze) — no Implement
---

# 📋 Prep Pipeline

## Pre-conditions
- constitution.md exists

## Steps
1. **@speckit.specify** — Generate spec.md
2. **@speckit.clarify** — Resolve ambiguity
3. **@speckit.plan** — Create plan.md + data-model.md
4. **GATE**: Constitution compliance check
5. **@speckit.tasks** — Create tasks.md
6. **@speckit.analyze** — Verify consistency

## Success Criteria
- ✅ spec.md + plan.md + tasks.md exists
- ✅ Coverage ≥ 90%, no constitution violations
- ⏸️ Stop here — DO NOT implement
"""


def wf_util_checklist():
    return r"""
---
description: Create/validate Requirements Checklist
---

# ✅ Requirements Checklist

## Steps
1. **@speckit.checklist** — Parse spec.md → create checklist
2. Link requirements → task IDs
3. Output: checklist.md

## Success Criteria
- ✅ Each requirement linked to ≥1 task
"""


def wf_util_content():
    return r"""
---
description: Content Strategy & Readability Audit
---

# 📝 Content Audit

## Pre-conditions
- Content pages created

## Steps
1. **@speckit.content** — Audit heading, readability, multimodal, fact-density
2. Output: content-guidelines.md

## Success Criteria
- ✅ Each page has 1 H1, correct hierarchy
- ✅ Readability guidelines documented
"""


def wf_util_diff():
    return r"""
---
description: Compare Artifacts (Spec vs Implementation)
---

# 🔀 Artifact Comparison

## Steps
1. **@speckit.diff** — Compare 2 versions/artifacts
2. Output: Added/Removed/Changed table + impact analysis

## Success Criteria
- ✅ Diff report generated
"""


def wf_util_migrate():
    return r"""
---
description: Migrate Legacy Code — Reverse-engineer existing codebase
---

# 🔄 Legacy Migration

## Pre-conditions
- Existing codebase with source code
- constitution.md setup (target standards)

## Steps
1. **@speckit.migrate** — Scan codebase:
   - Detect languages, frameworks, dependencies
   - Reverse-engineer data models, routes
   - Create draft spec.md
   - Assess tech debt → migration-risk.md
2. Review findings with developers
3. Continue with `/02-speckit.specify` to add new features

## Success Criteria
- ✅ Draft spec.md created from existing code
- ✅ migration-risk.md with tech debt inventory
"""


def wf_util_quizme():
    return r"""
---
description: Red Team - Ask critical questions to find edge cases
---

# 🎯 Red Team Quiz

## Pre-conditions
- spec.md + plan.md exists

## Steps
1. **@speckit.quizme** — Challenge spec+plan:
   - Boundary, concurrency, failure, security, scale questions
   - Max 5 questions, interactive Q&A
2. If issues are detected → update spec.md

## Success Criteria
- ✅ All edge cases have been addressed
"""


def wf_util_status():
    return r"""
---
description: Display Progress Dashboard
---

# 📊 Progress Dashboard

## Steps
1. **@speckit.status** — Parse tasks.md → display:
   - Per-phase progress bars
   - Total completion %
   - Pending tasks list

## Success Criteria
- ✅ Dashboard displayed
"""


def wf_util_taskstoissues():
    return r"""
---
description: Sync tasks.md → Issue Tracker
---

# 🔗 Issue Sync

## Pre-conditions
- tasks.md exists

## Steps
1. **@speckit.taskstoissues** — Parse tasks → generate issue export
2. Output: issues-export.md (ready to copy to GitHub/GitLab)

## Success Criteria
- ✅ issues-export.md generated
- ✅ Each task mapped into 1 issue
"""


def wf_util_uiux():
    return r"""
---
description: Set up/update UI/UX Design System & Standards
---

# 🎨 UI/UX Standards Setup

## Pre-conditions
- `constitution.md` already exists (for tech stack)

## Steps

1. **@speckit.uiux** — Domain & tech stack analysis
2. Recommended Brand Palette & Typography
3. Definition of Spacing & Grid system
4. Set up Core Components (Buttons, Cards, Inputs)
5. Output/Update: `.agents/knowledge_base/ui_ux_standards.md`

## Success Criteria
- ✅ `ui_ux_standards.md` exists with all sections Brand, Typography, Components.
- ✅ Mobile-first compliant design.
"""


def wf_debug():
    return r"""
---
description: Systematic Debugging
---

# 🐞 Systematic Debugging Pipeline

## Steps
1. **@speckit.debug** — Analyze errors and find Root Cause.
2. Reproduce errors via script/test.
3. Propose and implement Fix Plan.
"""


def wf_backlog():
    return r"""
---
description: Managing Ideas (Backlog) and scanning technical debt (TODO/FIXME)
---

# 📋 Backlog Management

## Steps
1. **@speckit.backlog** — Scans the codebase and updates the to-do list.
2. Categorize and prioritize work items.
"""


def wf_roadmap():
    return r"""
---
description: Manage high-level roadmaps (Milestones) and transitions between Phases
---

# 🗺️ Project Roadmap

## Steps
1. **@speckit.roadmap** — Update and track project Phases/Milestones.
"""


def wf_map():
    return r"""
---
description: Draw the architecture map and dependency diagram of the Codebase
---

# 🗺️ Codebase Mapping

## Steps
1. **@speckit.map** — Scan the entire project and generate architectural documents.
"""


def wf_uat():
    return r"""
---
description: UAT Analyzer - Analyze manual acceptance results and process gaps from the User.
---

# ✅ User Acceptance Testing (UAT)

## Steps
1. **@speckit.uat** — Collect feedback and create a feature improvement plan.
"""


def wf_wordpress():
    return r"""
---
description: WordPress Theme & Plugin Development Workflow
---

# WordPress Development

## Steps
1. **@speckit.wordpress** — Deploy themes/plugins according to professional WordPress standards.
"""


def wf_orchestrate():
    return r"""
---
description: Multi-Agent Orchestration - Select and coordinate agents by project_type + attributes
---

# 🧭 Multi-Agent Orchestration

## Pre-conditions
- `.agents/project.json` exists (has `project_type` + `attributes` )
- `.agents/agents/registry.json` exists
- `.agents/memory/constitution.md` exists

## Steps

1. **@orchestrator** — Resolve agent set:
   - Read `project.json.project_type` + `attributes`
   - `active = core + base[type] + modifiers[architecture|platforms|flags]`
   - Log list of activated agents (duplicate types)

2. Run the pipeline with the selected agent:
   - Specify → Clarify → Plan → Tasks → Implement → Verify
   - Each task attaches the tag `@agent:<name>` to route

3. **Routing**: Orchestrator giao task cho domain agent theo tag.
   - For example project_type= `game` → task gameplay route to `@speckit.gamedev`
   - For example `platforms:[ios]` → task mobile route to `@speckit.ios`

4. **Conflict resolution**: Constitution > Orchestrator > Domain Agent.

## Success Criteria
- ✅ Correct set of agents activated according to project_type + attributes
- ✅ Each task has a clear owner agent
- ✅ Does not violate the Constitution
"""


def wf_gamedev():
    return r"""
---
description: Game Development Full Lifecycle - GDD Core Loop, Game UI/UX, Audio, Save/Load, 60 FPS Engine Architecture, Steam/ASO Store Discovery
---

# 🎮 Game Development Lifecycle

## Pre-conditions
- `project.json.project_type` = `game`
- Target engine identified (Unity / Unreal / Godot / Phaser / PixiJS / Bevy / custom)

## Steps

1. **@speckit.gamedev** — Engine & Project Setup
   - Engine configuration, project hierarchy (`assets/`, `scenes/`, `scripts/`, `config/`, `audio/`), Docker environment for web games or native build CI.

2. **@speckit.gamedev** — Game Design (GDD) & Core Loop Mechanics
   - Define Core Gameplay Loop: `[Action] ➔ [Juice Feedback] ➔ [Reward / XP] ➔ [Upgrade] ➔ [Next Challenge]`.
   - Externalize balancing parameters into data files (`config/*.json` or CSV).

3. **@speckit.gamedev** — Core Architecture & 60 FPS Game Loop
   - Physics fixed timestep (`FixedUpdate`), variable render interpolation.
   - Entity-Component-System (ECS) or component composition, FSM state machines.

4. **@speckit.gamedev** — Game UI/UX & Controller Navigation
   - HUD screen anchoring (diegetic & non-diegetic overlays, floating combat text).
   - Gamepad / Controller first navigation with clear focus states and dynamic glyphs.
   - Screen shake trauma decay, hit-stop freeze frames, and UI particle juice.

5. **@speckit.gamedev** — Audio & Sound Mixer Pipeline
   - Master / Music / SFX / Voice mixer channels, audio pooling, 3D spatial sound.

6. **@speckit.gamedev** — Save/Load & State Persistence
   - Multi-slot versioned serialization, schema migration, Steam Cloud / mobile cloud compatibility.

7. **@speckit.gamedev & @speckit.game-native-js** — Asset Optimization & Performance
   - 60 FPS frame-budget profiling, zero allocation in hot loops (Object Pooling), 2D texture atlas / 3D LODs.

8. **@speckit.gamedev** — Store Discovery & Game GEO
   - Steam Store page (Short Hook, GIF description, Genre tags), Mobile ASO, Game GEO wiki (`llms.txt`), Press Kit.

9. **@speckit.tester** — Playtest & Verification
   - Unit test deterministic calculations (damage, progression) and playtest checklist.

## Success Criteria
- ✅ Game loop consistently maintains frame budget (60 FPS / 16.6ms).
- ✅ Zero gameplay balance hardcoding (100% data-driven config).
- ✅ Controller navigation & multi-resolution HUD work seamlessly on Steam Deck & Ultrawide.
- ✅ Save/Load preserves game state across game sessions with backward compatibility.
- ✅ Store discovery copy & tags optimized for Steam / ASO / AI Search.
"""


def wf_3d():
    return r"""---
description: 3D Modeling, Web 3D & Game 3D Workflow (Three.js, WebGL, Shader Optimization)
---

# 🧊 Workflow: speckit.3d

1. **@speckit.game-native-js** — Khởi tạo scene 3D (Three.js/R3F), camera, lights và asset loaders (GLTF/DRACO).
2. **@speckit.game-native-js** — Tối ưu hóa 60 FPS frame-budget, draw calls, LODs và PBR materials.
3. **@speckit.tester** — Kiểm thử render performance, zero memory leak và mobile fallback.
"""


def wf_full_stack_feature():
    return r"""---
description: Full-Stack Feature Orchestration Workflow (Frontend + Backend + DB Coordination)
---

# 🌐 Workflow: full-stack-orchestration

1. **@speckit.orchestrate** — Phân rã luồng kiến trúc Full-Stack thành các hợp đồng dữ liệu (API schemas, DDL).
2. **@speckit.backend** — Triển khai API, logic dịch vụ, xác thực và bảo mật endpoints.
3. **@speckit.frontend** — Xây dựng giao diện UI/UX theo chuẩn Anti-Glare & Zero-Annotation.
4. **@speckit.tester** — Kiểm thử tích hợp toàn diện qua Docker.
"""


def wf_conductor_implement():
    return r"""---
description: Conductor Feature Implementation Workflow (Spec-Driven Execution)
---

# 🚀 Workflow: conductor-implement

1. **@speckit.implement** — Thực thi task atomic từ `tasks.md` theo kiến trúc `plan.md`.
2. **@speckit.tester** — Chạy test suites trong Docker container, chứng minh kết quả PASS 100%.
3. **@speckit.reviewer** — Kiểm duyệt chất lượng code, bảo mật và chuẩn UI Anti-Glare.
"""


def wf_bumpversion():
    return r"""---
description: Update versions in project configuration files and prepare an approved release.
---

# Workflow: /bumpversion

1. Validate the requested `x.y.z` version.
2. Run the repository's version synchronization script in its required runtime.
3. Review the resulting diff and run the release verification suite.
4. Commit and tag only after verification passes.
5. Push the branch and tag only when the user explicitly requests publishing.
"""


def wf_ai_engineer():
    return r"""---
description: AI & LLM Architecture & RAG Pipeline Workflow
---

# 🤖 AI Engineering & RAG Pipeline Workflow

## Pre-conditions
- Model APIs configured in `.env` (`OPENAI_API_KEY`, `GEMINI_API_KEY`, `ANTHROPIC_API_KEY`, etc.)
- Vector DB instance or embedded client configured

## Steps
1. **@speckit.ai-engineer** — Ingestion & Chunking Design
   - Define chunk size, overlap, metadata schema, and vector embedding model.
2. **@speckit.ai-engineer** — Hybrid Search & Retrieval
   - Implement dense vector search + BM25 keyword search + Reranking.
3. **@speckit.ai-engineer** — Strict Tool Calling & Structured Output
   - Define typed Pydantic / Zod schemas for all model outputs.
4. **@speckit.ai-engineer** — Automated Evaluation & Quality Gates
   - Run Ragas/TruLens evals on Golden Test Datasets (faithfulness, relevancy).
"""


def wf_sre_observability():
    return r"""---
description: SRE & OpenTelemetry Observability Setup Workflow
---

# 📈 SRE & Observability Pipeline

## Pre-conditions
- Docker or Kubernetes deployment environment available

## Steps
1. **@speckit.sre-observability** — OpenTelemetry SDK Setup
   - Instrument HTTP/gRPC tracing with W3C context propagation.
2. **@speckit.sre-observability** — Prometheus Metrics & Dashboards
   - Implement RED (Rate, Errors, Duration) & USE metrics collectors.
3. **@speckit.sre-observability** — Structured Logging & Scrubbing
   - Emit JSON logs with `trace_id`, `span_id`, and zero secrets/PII.
4. **@speckit.sre-observability** — Health Probes & Graceful Shutdown
   - Set up isolated `/livez`, dependency-checked `/readyz`, and SIGTERM drainers.
"""


def wf_event_realtime():
    return r"""---
description: Realtime & Event-Driven Architecture Workflow
---

# ⚡ Realtime & Event-Driven Pipeline

## Pre-conditions
- Redis / RabbitMQ / Kafka service configured in `.env` and `docker-compose.yml`

## Steps
1. **@speckit.event-realtime** — Channel & Transport Design
   - Choose WebSocket (bidirectional) or SSE (unidirectional streaming).
2. **@speckit.event-realtime** — Multi-node Scaling & Heartbeat
   - Set up Redis Pub/Sub adapter and 30s ping/pong heartbeat.
3. **@speckit.event-realtime** — Transactional Outbox Pattern
   - Implement outbox table schema and asynchronous publisher worker.
4. **@speckit.event-realtime** — Idempotent Consumer & DLQ
   - Enforce message deduplication and dead-letter queue routing.
"""


def wf_payment_fintech():
    return r"""---
description: Payment Gateway & Idempotent Ledger Workflow
---

# 💳 Payment & FinTech Ledger Pipeline

## Pre-conditions
- Gateway API credentials configured in `.env` (Stripe, ZaloPay, MoMo, VNPay)
- Relational database available for ACID transactions

## Steps
1. **@speckit.payment-fintech** — Money Precision & Schema Setup
   - Use integer minor units or `DECIMAL(18, 4)`. Absolute ban on `float`.
2. **@speckit.payment-fintech** — RFC 8935 Idempotency Key Middleware
   - Implement Redis-backed atomic distributed locks and response caching.
3. **@speckit.payment-fintech** — Raw Body Webhook Signature Verification
   - Verify HMAC SHA-256 signatures with timestamp anti-replay validation.
4. **@speckit.payment-fintech** — Double-Entry Ledger & State Machine
   - Create balanced immutable journal entries ($\sum \text{Debit} = \sum \text{Credit}$).
"""


# =============================================================================

def wf_game_embedded():
    return r"""
---
description: Embedded Game Lifecycle - Unity WebGL / Godot WASM bridge and responsive shell
---

# Embedded Game Lifecycle

## Preconditions
- Confirm the engine export, target browsers, and `game_embedded` project type.
- Identify cross-origin, compression, asset-cache, input, audio, and platform constraints.

## Steps
1. Configure COOP/COEP, WASM MIME types, and Brotli/Gzip assets.
2. Define typed host-to-game and game-to-host events with lifecycle failures.
3. Build responsive shell, loading progress, fullscreen, orientation, and focus isolation.
4. Verify bridge round trips, cache behavior, mobile input, and cross-browser support in Docker.

## Completion Gate
Evidence shows valid headers, bridge payload integrity, responsive loading, and no console errors.
"""


def wf_game_native_js():
    return r"""
---
description: Native JS/TS Web Game Lifecycle - fixed loop, pooling, HUD, input, and profiling
---

# Native JS/TS Web Game Lifecycle

## Preconditions
- Confirm the engine, target browsers, frame budget, and `game_native_js` project type.
- Identify simulation, rendering, asset, input, audio, and multiplayer boundaries.

## Steps
1. Establish a clamped fixed-step simulation and interpolated render loop.
2. Pool hot-path entities, use atlases, and externalize typed balance data.
3. Compose canvas rendering with accessible DOM HUD and unified input.
4. Profile frame time, memory, input, audio, and responsive behavior in Docker.

## Completion Gate
Evidence shows stable frame budget, deterministic mechanics, readable HUD, and no memory leaks.
"""


def wf_speckit_fix():
    return r"""
---
description: Tự động đọc Bug Report / Review của ChatGPT/Tech Lead và tiến hành sửa lỗi
---

# 🔧 Fix Code theo Review / Bug Report

Workflow này dành cho **Antigravity (Tier 2 - Senior Coder)** tự động đọc kết quả review hoặc báo cáo lỗi từ **ChatGPT / Tech Lead (Tier 1 & 3)** và tiến hành sửa lỗi hoặc giải trình.

## Pre-conditions
- Đã có file `.agents/specs/[feature]/bug_report.md` hoặc ghi chú review từ ChatGPT/Tech Lead.

## Steps

1. **Xác định Feature & Đọc Báo cáo Lỗi**:
   - Mở file `.agents/specs/[feature]/bug_report.md` (hoặc file review gần nhất).
   - Đọc từng lỗi, phân loại mức độ nghiêm trọng (P0 Blocker, P1 Critical, P2 Major, P3 Minor).

2. **Kiểm tra và Thẩm tra Thực tế**:
   - Đối chiếu từng lỗi được báo với mã nguồn hiện tại và hợp đồng trong `plan.md` / `spec.md`.
   - Phân định rõ:
     - **Nếu lỗi ĐÚNG**: Tái hiện lỗi, viết test case tái hiện, tiến hành vá lỗi tận gốc (không chắp vá).
     - **Nếu code ĐÃ ĐÚNG (False Positive)**: Giữ nguyên code, chuẩn bị lý lẽ giải trình kỹ thuật rõ ràng dựa trên `spec.md` và `plan.md`.

3. **Chạy Kiểm thử trong Docker**:
   - Mọi bản vá lỗi phải được chạy thử và vượt qua kiểm thử trong Docker container (Docker-First Policy).

4. **Atomic Git Commit**:
   - Commit Git cho từng lỗi đã sửa: `fix([scope]): [mô tả ngắn gọn lỗi đã vá]`.

5. **Cập nhật Báo cáo**:
   - Đánh dấu trạng thái `[RESOLVED]` vào các lỗi đã sửa trong `bug_report.md`.
   - Nếu có lỗi không cần sửa, ghi chú lý do `[INVALID - EXPLAINED]`.
   - Xuất báo cáo ngắn gọn và bàn giao lại cho ChatGPT/Tech Lead kiểm tra lại.

## Guard Rails
- TUYỆT ĐỐI KHÔNG tự ý kích hoạt hoặc gợi ý lệnh `/goal`.
- Đóng task tuần tự sau khi sửa xong.
"""


def wf_bro_mcp_loop():
    return r"""---
description: Run the autonomous multi-agent development loop with bro-mcp (Plan -> Dispatch -> Implement -> Review Triad -> Self-Healing Loop)
---

# 🔁 Autonomous Multi-Agent Loop Workflow

## Pre-conditions
- `bro-mcp` server is running on `http://localhost:3088` (run `docker compose up -d` in `f:\wedabro\bro-mcp` if down)
- MCP client (Codex, Cursor, or Antigravity) is connected to `http://localhost:3088/sse`

## Steps

1. **Activate Skill**: Load `@bro-mcp-loop` skill.
2. **Phase 1 - Lead Dispatch**:
   - Synthesize requirements and write 2-4 Acceptance Criteria.
   - Dispatch task via MCP tool: `bro_dispatch_task(title, description, acceptanceCriteria, assignedTo="antigravity")`.
3. **Phase 2 - Execution**:
   - Antigravity fetches task via `bro_fetch_task`.
   - Write code, build, test, capture UI.
   - Submit work via `bro_submit_for_review`.
4. **Phase 3 - Review Triad & Loop**:
   - Review Triad (Code, UI, QA) evaluates.
   - If rejected: Self-healing revision loop triggers until resolved.
   - If approved: Complete task via `bro_complete_task`.

## Success Criteria
- ✅ All Acceptance Criteria met with 0 failing tests.
- ✅ Quality score >= 80/100 from Review Triad.
- ✅ Task marked as COMPLETED.
"""


# =============================================================================
# WORKFLOW TEMPLATE MAP — Complete mapping for all workflows
# =============================================================================
WORKFLOW_TEMPLATE_MAP = {
    "00-speckit.all": wf_00_all,
    "01-speckit.constitution": wf_01_constitution,
    "02-speckit.specify": wf_02_specify,
    "03-speckit.clarify": wf_03_clarify,
    "04-speckit.plan": wf_04_plan,
    "05-speckit.tasks": wf_05_tasks,
    "06-speckit.analyze": wf_06_analyze,
    "07-speckit.implement": wf_07_implement,
    "08-speckit.checker": wf_08_checker,
    "09-speckit.tester": wf_09_tester,
    "10-speckit.reviewer": wf_10_reviewer,
    "11-speckit.validate": wf_11_validate,
    "12-speckit.seo": wf_12_seo,
    "13-speckit.geo": wf_13_geo,
    "speckit.identity": wf_identity,
    "speckit.devops": wf_devops,
    "speckit.prepare": wf_prepare,
    "util-speckit.checklist": wf_util_checklist,
    "util-speckit.content": wf_util_content,
    "util-speckit.diff": wf_util_diff,
    "util-speckit.migrate": wf_util_migrate,
    "util-speckit.quizme": wf_util_quizme,
    "util-speckit.status": wf_util_status,
    "util-speckit.taskstoissues": wf_util_taskstoissues,
    "util-speckit.bumpversion": wf_bumpversion,
    "util-speckit.uiux": wf_util_uiux,
    "speckit.debug": wf_debug,
    "speckit.fix": wf_speckit_fix,
    "speckit.backlog": wf_backlog,
    "speckit.roadmap": wf_roadmap,
    "speckit.map": wf_map,
    "speckit.uat": wf_uat,
    "speckit.wordpress": wf_wordpress,
    "speckit.orchestrate": wf_orchestrate,
    "speckit.gamedev": wf_gamedev,
    "speckit.3d": wf_3d,
    "full-stack-orchestration-full-stack-feature": wf_full_stack_feature,
    "conductor-implement": wf_conductor_implement,
    "speckit.ai-engineer": wf_ai_engineer,
    "speckit.sre-observability": wf_sre_observability,
    "speckit.event-realtime": wf_event_realtime,
    "speckit.payment-fintech": wf_payment_fintech,
    "speckit.game-embedded": wf_game_embedded,
    "speckit.game-native-js": wf_game_native_js,
    "bro-mcp-loop": wf_bro_mcp_loop,
}
