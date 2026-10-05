# 🏛️ BLUEPRINT KIẾN TRÚC AUTONOMOUS MULTI-AGENT DEV LOOP (R3)
## Đặc Tả Kỹ Thuật Đội Ngũ Tác Nhân Tự Trị Phân Cấp & Cơ Chế Sửa Lỗi Khép Kín (Self-Driving Software Studio)

> **Mã Định Danh Tài Liệu**: `ARCH-SPEC-R3-AUTONOMOUS-LOOP`  
> **Dự Án**: `bro-skills` — Spec-Driven Development (SDD) Multi-Agent Kit  
> **Milestone**: M3 (Deliverable R3)  
> **Phiên Bản**: 1.0.0 (Production-Grade Release)  
> **Ngày Ban Hành**: 2026-10-01  
> **Trạng Thái**: Approved & Authoritative Architecture Blueprint  
> **Tiêu Chuẩn Tuân Thủ**: Constitution (§0 - §7), UI/UX Standards (`ui_ux_standards.md`), Docker-First Policy, 15-Minute Atomic Rule, JSON Schema Draft-07  

---

## 1. TÓM TẮT ĐIỀU HÀNH & TRIẾT LÝ HỆ THỐNG (EXECUTIVE ARCHITECTURE SUMMARY)

### 1.1. Sứ Mệnh (Mission): Self-Driving Dev Studio
Mục tiêu tối thượng của **Autonomous Multi-Agent Dev Loop** là chuyển đổi mô hình tương tác AI truyền thống—vốn là mô hình "Prompt-Response" rời rạc, đòi hỏi con người phải liên tục sao chép lỗi giữa terminal và cửa sổ chat, dễ bị phân mảnh ngữ cảnh và sinh ra lỗi hồi quy—thành một **Phòng Phát Triển Phần Mềm Tự Trị Khép Kín (Self-Driving Dev Studio)**.

Hệ thống hoạt động như một nhóm kỹ thuật độc lập chất lượng cao:
- Tiếp nhận yêu cầu nghiệp vụ cấp cao (Natural Language Requirements hoặc Spec).
- Tự động phân rã thành Đồ thị phụ thuộc tác vụ nguyên tử (**Dependency DAG**).
- Khóa cứng Hợp đồng Dữ liệu (**Data Contracts**) trước khi viết bất kỳ dòng mã nào.
- Phân công các **Chuyên viên AI Chuyên Trách** (Specialist Implementers) phát triển từng module nhỏ lẻ theo giới hạn nghiêm ngặt (15-Minute Rule: $\le 3$ files/task).
- Tự động sinh bộ kiểm thử phản biện sắc bén (**Auto-Test Generator**), đóng vai trò đối thủ (Red-Team) tìm kiếm mọi góc chết, kịch bản lỗi và điều kiện biên.
- Thực thi kiểm thử độc lập trong môi trường **Docker container cô lập, non-root** (`Docker QA Runner`).
- Vận hành **Hội đồng Thẩm định 3 Trụ cột** (**Review Triad Council**) để đánh giá khắt khe về Kiến trúc/Clean Code, Thẩm mỹ UI/UX Anti-Glare/Zero-Annotation, và An ninh bảo mật.
- Khi có bất kỳ lỗi nào phát sinh, hệ thống tự động trích xuất nguyên nhân gốc, đóng gói thành vé chẩn đoán (**StructuredFeedbackTicket**) và kích hoạt **Vòng lặp Tự lành (Self-Healing Loop)** sửa lỗi tự động mà **hoàn toàn không cần con người can thiệp giữa chừng (Zero Human-In-The-Loop during iteration)**.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        TRIẾT LÝ CỐT LÕI CỦA DEV LOOP TỰ TRỊ                           │
├────────────────────────────────┬───────────────────────────────────────────────────────┤
│ 1. Hierarchical Separation     │ Tách biệt tuyệt đối giữa Chỉ huy (Orchestrator),     │
│    of Concerns                 │ Kiến trúc (Architect), Thi công (Implementers),      │
│                                │ Phản biện (QA Generator), và Giám sát (Triad).        │
├────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 2. Opaque-Box Testing          │ Lập trình viên không tự chấm bài của mình. Test suite │
│    & Adversarial QA            │ do Red-Team Test Generator sinh độc lập, kiểm tra     │
│                                │ hộp mờ/hộp đen hành vi thực tế trong Container.       │
├────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 3. Zero Human-In-The-Loop      │ Vòng lặp sửa lỗi chạy tự động hoàn toàn; chỉ leo thang│
│    Iteration                   │ lên người dùng khi Circuit Breaker ngắt mạch.          │
├────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 4. Bounded Execution &         │ Ngăn chặn tràn token (Micro-Context Isolation,        │
│    Resource Safety             │ Diff-only payloads) và chống lặp vô tận (Max 3 loops).│
└────────────────────────────────┴───────────────────────────────────────────────────────┘
```

---

## 2. KIẾN TRÚC ĐỘI NGŨ 4 TẦNG & 8 VAI TRÒ CHUYÊN TRÁCH (4-TIER / 8-SPECIALIST ROLES)

Kiến trúc phân rã nhân sự AI thành **4 tầng chức năng (4 Tiers)** với **8 vai trò chuyên môn hóa sâu (8 Specialist Roles)**. Không một tác nhân nào được phép kiêm nhiệm chéo thẩm quyền.

```
                              ┌───────────────────────────────────┐
                              │         USER / SPEC REQ           │
                              └─────────────────┬─────────────────┘
                                                │
                                                ▼
     ═══════════════════════════════════════════════════════════════════════════════
     TẦNG 1: LEADERSHIP & ARCHITECTURAL GOVERNANCE (TIER 1)
     ═══════════════════════════════════════════════════════════════════════════════
               ┌─────────────────────────────────────────────────────┐
               │ 1. LEAD ORCHESTRATOR SUBAGENT (@orchestrator)       │
               │ - WBS Decomposition -> Topological DAG Generation   │
               │ - Global State Machine & Execution Scheduling       │
               │ - Token Budget Monitoring & Circuit Breaker Guard   │
               └──────────────────────────┬──────────────────────────┘
                                          │ Phê duyệt WBS
                                          ▼
               ┌─────────────────────────────────────────────────────┐
               │ 2. SYSTEM ARCHITECT SUBAGENT (@architect)           │
               │ - Data Contracts Definition (types.ts, DTO, DDL)    │
               │ - API Schemas (OpenAPI 3.1) & Interface Boundaries │
               │ - Contract Freeze Authority & Sign-Off Gate         │
               └──────────────────────────┬──────────────────────────┘
                                          │ Khóa hợp đồng (Frozen Contract)
                                          ▼
     ═══════════════════════════════════════════════════════════════════════════════
     TẦNG 2: CORE SPECIALIST IMPLEMENTERS (TIER 2) — 15-Minute Rule (<= 3 files)
     ═══════════════════════════════════════════════════════════════════════════════
             │                             │                             │
             ▼                             ▼                             ▼
   ┌───────────────────┐         ┌───────────────────┐         ┌───────────────────┐
   │ 3. DATABASE       │         │ 4. BACKEND        │         │ 5. FRONTEND       │
   │    SPECIALIST     │         │    ENGINEER       │         │    UI/UX DEV      │
   │ - Migrations/DDL  │         │ - API Routes      │         │ - Zero-Annotation │
   │ - Indexes/Seeds   │         │ - Business Logic  │         │ - Anti-Glare #F8..│
   │ - ACID Integrity  │         │ - Auth/RBAC/ENV   │         │ - 1:1 Skeleton    │
   └─────────┬─────────┘         └─────────┬─────────┘         └─────────┬─────────┘
             │                             │                             │
             └─────────────────────────────┼─────────────────────────────┘
                                           │ Mã nguồn hoàn thành (Code Diffs)
                                           ▼
     ═══════════════════════════════════════════════════════════════════════════════
     TẦNG 3: ADVERSARIAL QA & EXECUTION ENGINE (TIER 3)
     ═══════════════════════════════════════════════════════════════════════════════
               ┌─────────────────────────────────────────────────────┐
               │ 6. AUTO-TEST GENERATOR SUBAGENT (@test_generator)   │
               │ - Red-Team Adversarial Unit & Integration Tests     │
               │ - Edge Cases, Concurrency, Failure Paths, Boundary  │
               └──────────────────────────┬──────────────────────────┘
                                          │ Test Suite hoàn chỉnh
                                          ▼
               ┌─────────────────────────────────────────────────────┐
               │ 7. DOCKER QA RUNNER SUBAGENT (@docker_runner)       │
               │ - Ephemeral Test Container Execution (10001:10001) │
               │ - Port ENV-First, Non-Root, Isolated Network        │
               │ - ANSI Sanitization & Diagnostic Parsing (JSON)     │
               └──────────────────────────┬──────────────────────────┘
                                          │
                     ┌────────────────────┴────────────────────┐
                     │ [FAIL / CRASH]                          │ [100% PASS]
                     ▼                                         ▼
           ┌───────────────────┐             ═════════════════════════════════
           │ STRUCTURED FEED-  │             TẦNG 4: REVIEW TRIAD COUNCIL
           │ BACK TICKET       │             ═════════════════════════════════
           │ (Auto Self-Heal)  │                               │
           └─────────┬─────────┘             ┌─────────────────┼─────────────────┐
                     │                       ▼                 ▼                 ▼
                     ▼             ┌─────────────────┐ ┌───────────────┐ ┌───────────────┐
           Bơm vé lỗi trả về       │ 8a. JUDGE 1:    │ │ 8b. JUDGE 2:  │ │ 8c. JUDGE 3:  │
           Implementer tự sửa      │ CODE & ARCH     │ │ UI/UX ANTI-   │ │ SECURITY      │
           (Tối đa 3 vòng lặp)     │ QUALITY         │ │ GLARE & SLOP  │ │ HARDENING     │
                                   └────────┬────────┘ └───────┬───────┘ └───────┬───────┘
                                            │                  │                 │
                                            └──────────────────┼─────────────────┘
                                                               │
                                       ┌───────────────────────┴───────────────────────┐
                                       │ Bị Từ Chối (< 85 hoặc Blocker)                │ Phê Duyệt (>= 85 & 0 Blocker)
                                       ▼                                               ▼
                             Tạo Actionable Revision                           ATOMIC GIT COMMIT
                             Ticket -> Self-Heal                               & RELEASE SIGN-OFF
```

---

### 2.1. Phân Tích Chi Tiết 8 Vai Trò Chuyên Trách

#### Vai Trò 1: Lead Orchestrator (`@orchestrator`)
- **Tầng**: Tier 1 — Leadership & Governance.
- **Ranh Giới (Boundary)**: Điều phối tiến trình cấp cao, KHÔNG trực tiếp viết code tính năng hay sửa logic nghiệp vụ.
- **Đầu Vào (Inputs)**: Yêu cầu người dùng (User Request), `spec.md`, Hiến chương (`constitution.md`).
- **Đầu Ra (Outputs)**: Đồ thị phụ thuộc tác vụ (`TaskDAG` - file `.agents/specs/[feature]/dag.json`), lệnh phân bổ dispatch, báo cáo tổng kết (`walkthrough.md`).
- **Hành Vi & Trách Nhiệm Vận Hành**:
  1. Phân tích đặc tả kỹ thuật, chia nhỏ WBS thành các tác vụ nguyên tử tuân thủ quy tắc 15 phút ($\le 3$ files).
  2. Xác lập trật tự sắp xếp tô-pô (Topological Sort) cho DAG; phát hiện và chặn đứng phụ thuộc vòng tròn (Cyclic Dependencies).
  3. Quản lý trạng thái vòng đời từng task thông qua State Machine.
  4. Giám sát ngân sách Token, ngắt mạch (Circuit Breaker) khi tác vụ lặp quá 3 lần hoặc phát hiện dao động đảo mã (AST oscillation).
  5. Bảo đảm tính không xung đột (Concurrency Control): Không bao giờ giao 2 subagents sửa cùng một file tại cùng một thời điểm.

#### Vai Trò 2: System Architect (`@architect`)
- **Tầng**: Tier 1 — Leadership & Governance.
- **Ranh Giới**: Định nghĩa cấu trúc dữ liệu, giao diện và ranh giới hệ thống; KHÔNG viết mã thi công chi tiết của endpoint.
- **Đầu Vào**: `spec.md`, WBS DAG từ `@orchestrator`, kiến trúc hiện tại của dự án.
- **Đầu Ra**: Hợp đồng Dữ liệu Khóa cứng (`Frozen Contracts`) bao gồm: TypeScript Interfaces (`types.ts`), OpenAPI Specification (`openapi.yaml`), Prisma/SQL DDL Schemas lưu tại `.agents/specs/[feature]/contracts/`.
- **Hành Vi & Trách Nhiệm Vận Hành**:
  1. Thiết kế dữ liệu theo Domain-Driven Design (Bounded Contexts, Ubiquitous Language).
  2. Ký duyệt đóng băng hợp đồng (**Contract Freeze Sign-off**). Sau khi ký, hợp đồng trở thành bất biến (Immutable).
  3. Thẩm định mọi đề xuất thay đổi hợp đồng từ Implementer; từ chối mọi nỗ lực tự ý sửa đổi kiểu dữ liệu mà không thông qua quy trình phê duyệt kiến trúc.

#### Vai Trò 3: Database Specialist (`@database`)
- **Tầng**: Tier 2 — Core Specialist Implementers.
- **Ranh Giới**: Quản trị dữ liệu, lược đồ, di chuyển (migrations), và chỉ mục (indexes); KHÔNG can thiệp vào tầng UI hay routing HTTP.
- **Đầu Vào**: Contract DDL từ `@architect`, Task assignment từ `@orchestrator`.
- **Đầu Ra**: File migration có thể rollback, script tạo index, dữ liệu seed phục vụ test.
- **Hành Vi & Trách Nhiệm Vận Hành**:
  1. Viết migration tuần tự, an toàn, hỗ trợ cả `up` và `down` (Alembic / Prisma / Knex / raw SQL).
  2. Đánh chỉ mục bắt buộc trên mọi Foreign Key, Unique Constraints và các cột tìm kiếm tần suất cao.
  3. Đảm bảo toàn vẹn giao dịch (ACID Invariants); cấm triệt để lệnh xóa dữ liệu phá hủy (`DROP TABLE`, `TRUNCATE`) trong môi trường production.
  4. Tuân thủ 15-Minute Rule: Tối đa 3 files cho mỗi atomic task.

#### Vai Trò 4: Backend Engineer (`@backend`)
- **Tầng**: Tier 2 — Core Specialist Implementers.
- **Ranh Giới**: Xây dựng controllers, services, middleware, truy vấn DB; KHÔNG sửa đổi contracts của `@architect` và KHÔNG viết CSS/HTML.
- **Đầu Vào**: Frozen Contracts, Task Spec, Database schema.
- **Đầu Ra**: Mã nguồn backend hoàn chỉnh, file cấu hình `.env.example`, git diff.
- **Hành Vi & Trách Nhiệm Vận Hành**:
  1. Thi công API endpoints đúng 100% chữ ký hàm và kiểu trả về trong Frozen Contract.
  2. Triệt để áp dụng **ENV-First Policy**: Không hardcode tokens, URLs, ports, credentials. Kiểm tra và validate biến môi trường khi nạp (`throw new Error()` nếu thiếu critical vars).
  3. Xây dựng cây xử lý ngoại lệ phân cấp (`exceptions.py` / custom Error classes); cấm triệt để nuốt lỗi `except Exception: pass`.
  4. Không để lại bất kỳ `TODO`, `FIXME`, hoặc mã giả (placeholder).

#### Vai Trò 5: Frontend UI/UX Developer (`@frontend`)
- **Tầng**: Tier 2 — Core Specialist Implementers.
- **Ranh Giới**: Giao diện người dùng, component styling, state management phía client; KHÔNG can thiệp mã nguồn server hay trực tiếp truy vấn cơ sở dữ liệu.
- **Đầu Vào**: UI wireframes/specs, API client contracts từ `@architect`.
- **Đầu Ra**: Các React/Vue/HTML components, CSS modules, giao diện responsive, visual regression test snapshots.
- **Hành Vi & Trách Nhiệm Bắt Buộc (Tuân thủ UI/UX Standards)**:
  1. **Nguyên Tắc Zero-Annotation & Self-Explanatory UI**: TUYỆT ĐỐI KHÔNG thêm khối chú thích, thanh chú giải (legend), ghi chú màu sắc hay hint text thừa thãi dưới các card, biểu đồ, bảng. Dành 100% không gian cho dữ liệu nghiệp vụ chính và nút bấm hành động trực tiếp.
  2. **Tiêu Chuẩn Chống Chói & Bảo Vệ Thị Giác (Anti-Glare Standard)**:
     - **CẤM NỀN TRẮNG TINH**: Cấm dùng `#FFFFFF` làm nền toàn màn hình (Body/Canvas).
     - **NỀN CANVAS BẮT BUỘC**: Sử dụng nền canvas dịu mắt: Off-White `#F8F9FA`, Bone `#F9F9F8`, hoặc Slate `#F5F6F8`.
     - **MÀU CHỮ CHUẨN**: Deep Charcoal `#1E293B` hoặc Slate `#111827`. Cấm đen tuyền 100% `#000000`.
     - **GIỚI HẠN BÃO HÒA**: Saturation $\le 75\%$, tỷ lệ tương phản êm dịu 7:1 – 12:1. Dark Mode bắt buộc dùng `#090D16` hoặc `#0F172A`.
     - **QUY TẮC MÀU 60-30-10**: 60% nền dịu mắt, 30% bề mặt card/panel (`#FFFFFF` chỉ được dùng trên bề mặt card nhỏ có viền border tinh tế), 10% màu nhấn (Accent).
  3. **1:1 Skeleton Loading**: Mọi thành phần bất đồng bộ bắt buộc phải có Skeleton Loader khớp kích thước 1:1 với component thật để loại bỏ hiện tượng giật gián đoạn bố cục (Cumulative Layout Shift - CLS = 0).

#### Vai Trò 6: Auto-Test Generator (`@test_generator` — Red-Team QA)
- **Tầng**: Tier 3 — Adversarial QA & Execution Engine.
- **Ranh Giới**: Độc lập sinh bộ kiểm thử sắc bén; TUYỆT ĐỐI KHÔNG sửa mã nguồn ứng dụng để giúp test pass.
- **Đầu Vào**: `spec.md`, Frozen Contracts, Git Diff từ Implementer.
- **Đầu Ra**: Bộ test suites hoàn chỉnh (`tests/unit/`, `tests/integration/`, `tests/edge_cases/`).
- **Hành Vi & Danh Mục Kiểm Thử Bắt Buộc**:
  1. **Happy Path Tests**: Kiểm tra hành vi đúng chuẩn của các chức năng chính.
  2. **Boundary Value Analysis (BVA)**: Kiểm tra các giá trị biên (0, -1, Max Int, Empty string, String > 4096 ký tự, Unicode, Emojis, Leap year).
  3. **Failure Path & Chaos Tests**: Mô phỏng DB disconnection, timeout, HTTP 401/403/500, corrupt JSON payload, thiếu trường bắt buộc.
  4. **Idempotency & Race Condition Tests**: Gửi lặp lại cùng một request 2 lần liên tiếp (chống duplicate payment/record), kiểm tra atomic rollback khi xảy ra lỗi giữa chừng.
  5. Cấm hạ thấp assertion: Không được phép làm mềm assertion (`assert True`) để gian lận kết quả kiểm thử.

#### Vai Trò 7: Docker QA Runner (`@docker_runner` — Execution Engine)
- **Tầng**: Tier 3 — Adversarial QA & Execution Engine.
- **Ranh Giới**: Thực thi mã và tests trong môi trường container cô lập; phân tích log; KHÔNG tự ý phán xét nghiệp vụ ngoài kết quả runtime thực tế.
- **Đầu Vào**: Test suite từ `@test_generator`, mã nguồn từ Implementer, cấu hình `docker-compose.yml`.
- **Đầu Ra**: `DockerExecutionReport` (JSON) chứa exit code, thời lượng, số lượng test pass/fail và stack traces đã lọc rác.
- **Hành Vi & Trách Nhiệm Vận Hành**:
  1. Khởi tạo container dùng một lần (`docker compose run --rm --no-deps test-runner`).
  2. **Quyền Hạn An Toàn**: Bắt buộc chạy với người dùng non-root (`user: "10001:10001"`) theo Constitution §2. Cấm chạy quyền `root`.
  3. **ENV-First & Cổng Động**: Tự động bind cổng linh hoạt từ file `.env`, kiểm tra xung đột cổng trước khi start.
  4. **Log Sanitization & Diagnostic Parsing**: Lọc bỏ toàn bộ chuỗi ANSI escape codes, loại bỏ stack frame nội bộ của thư viện (framework suppression), trích xuất chính xác 25 dòng quanh điểm ném ngoại lệ.
  5. Khi exit code $\ne 0$ hoặc test fail, tự động tạo vé lỗi `StructuredFeedbackTicket`.

#### Vai Trò 8: Review Triad Council (`@review_triad` — Hội Đồng 3 Thẩm Phán)
- **Tầng**: Tier 4 — Review Triad Council.
- **Ranh Giới**: Thẩm định chất lượng độc lập, khách quan; không thiên vị; có quyền phủ quyết (Veto Power).
- **Đầu Vào**: Git Diff, DockerExecutionReport, UI Screenshots/Renderings.
- **Đầu Ra**: `TriadReviewScorecard` (JSON) gồm điểm số chi tiết, danh sách blockers và quyết định (APPROVED / REJECTED_NEEDS_REVISION).
- **Hội Đồng Gồm 3 Thẩm Phán Chuyên Biệt**:
  1. **Judge 1: Code Quality & Architecture**:
     - Tiêu chí: SOLID, DRY, KISS, Cyclomatic Complexity $\le 10$, Type-safety (zero `any`, full type annotations), Exception tree, tuân thủ Frozen Contracts.
  2. **Judge 2: UI/UX Anti-Glare & Anti-Slop**:
     - Tiêu chí: Zero-Annotation (không chú thích rác dưới biểu đồ), cấm nền `#FFFFFF` toàn canvas, cấm chữ `#000000`, độ bão hòa $\le 75\%$, tỷ lệ 60-30-10, có 1:1 Skeleton Loaders.
  3. **Judge 3: Security Hardening & Vulnerability**:
     - Tiêu chí: OWASP Top 10, quét Secret/Token leak bằng regex, phân quyền RBAC, container non-root compliance, CVEs kiểm tra thư viện.
- **Thuật Toán Phê Duyệt Đồng Thuận (Consensus Algorithm & Dynamic Re-normalization)**:
  $$\text{OverallScore} = 0.40 \times \text{CodeScore} + 0.30 \times \text{UIUXScore} + 0.30 \times \text{SecurityScore}$$
  $$\text{Gate Verdict} = \begin{cases} \text{APPROVED} & \text{nếu } \text{OverallScore} \ge 85 \text{ VÀ } \text{Count}(\text{Blockers}) = 0 \\ \text{REJECTED} & \text{nếu } \text{OverallScore} < 85 \text{ HOẶC } \text{Count}(\text{Blockers}) > 0 \end{cases}$$
  
  *Quy Tắc Xử Lý Tác Vụ Không Có UI (Non-UI Tasks / Backend / DB)*:
  Đối với các tác vụ thuần Backend (API routes, services), Database (migrations DDL, indexes), hoặc CLI/DevOps không có giao diện người dùng, Thẩm phán UI/UX (`Judge 2`) được đánh giá là không áp dụng (`isApplicable: false`). Để tránh bế tắc tiến trình (Deadlock điểm số):
  - **Quy tắc Chuẩn Hóa Điểm Mặc Định (Default Full Credit)**: Tác vụ tự động nhận $\text{UIUXScore} = 100/100$ kèm ghi chú `"N/A - Non-UI Task: Full credit assigned"`.
  - **Quy tắc Tái Phân Bổ Trọng Số Động (Dynamic Weight Re-normalization)**:
    $$\text{OverallScore} = \frac{\sum_{i \in \text{ApplicableJudges}} w_i S_i}{\sum_{i \in \text{ApplicableJudges}} w_i} = \frac{0.40 \times \text{CodeScore} + 0.30 \times \text{SecurityScore}}{0.70} \approx 0.5714 \times \text{CodeScore} + 0.4286 \times \text{SecurityScore}$$
    Cả hai phương pháp đều đảm bảo các tác vụ Backend / Database đạt chuẩn kỹ thuật và bảo mật hoàn hảo có thể đạt điểm tối đa 100/100 và vượt cổng kiểm soát một cách công bằng.

---

### 2.2. Ma Trận Phân Bổ Trách Nhiệm RACI (RACI Responsibility Matrix)

| Giai Đoạn / Hoạt Động | Orchestrator | Architect | Implementers | Test Gen | Docker Runner | Review Triad |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Phân tích bài toán & Lập DAG | **A / R** | C | I | I | I | I |
| Thiết kế & Đóng băng Contracts | A | **R** | C | C | I | C |
| Thi công mã nguồn (15-min task) | A | I | **R** | I | I | I |
| Sinh Adversarial Test Suites | A | C | I | **R** | I | I |
| Chạy Test trong Docker Container | A | I | I | I | **R** | I |
| Trích xuất Stack Trace & Vé Lỗi | A | I | I | I | **R** | I |
| Thẩm định Hội đồng 3 Trụ Cột | A | I | I | I | I | **A / R** |
| Tự sửa lỗi (Self-Healing Loop) | A | I | **R** | C | C | C |
| Atomic Git Commit & Đóng Task | **A / R** | I | I | I | I | I |

*(Chú thích: **R** = Responsible - Người thực hiện; **A** = Accountable - Người chịu trách nhiệm phê duyệt cuối cùng; **C** = Consulted - Người được tham vấn; **I** = Informed - Người được thông báo).*

---

## 3. CƠ CHẾ ĐÁNH CHẶN LỖI 5 CẤP ĐỘ & VÒNG LẶP TỰ LÀNH (5-TIER ERROR INTERCEPTION & SELF-HEALING)

### 3.1. Kim Tự Tháp Đánh Chặn Thất Bại (5-Tier Interception Pyramid)

Mọi sai sót kỹ thuật đều bị đánh chặn tại cấp độ sớm nhất có thể để tiết kiệm tài nguyên và bảo vệ hệ thống:

```
                  ▲
                 / \
                / L5\     CẤP 5: TRIAD REVIEW GATE (Score < 85, Zero-Annotation, Anti-Glare, Sec)
               /-----\
              /  L4   \    CẤP 4: SECURITY AUDIT GATE (Secret leak, OWASP flaw, root container)
             /---------\
            /    L3     \   CẤP 3: ADVERSARIAL TEST SUITE GATE (Assertion failure, timeout, edge fail)
           /-------------\
          /      L2       \  CẤP 2: COMPILATION & DOCKER RUNTIME GATE (Exit code != 0, OOM, Port crash)
         /-----------------\
        /        L1         \ CẤP 1: SYNTAX & STATIC TYPING GATE (Linter, mypy, tsc, syntax error)
       └─────────────────────┘
```

1. **Cấp 1: Syntax & Static Typing Gate**:
   - Công cụ: `ruff check`, `mypy --strict`, `tsc --noEmit`.
   - Mục tiêu: Bắt lỗi cú pháp, thiếu import, sai kiểu dữ liệu ngay trước khi đóng gói container.
2. **Cấp 2: Compilation & Docker Runtime Gate**:
   - Công cụ: `docker compose build`, `docker compose run`.
   - Mục tiêu: Bắt lỗi build container, thiếu biến môi trường bắt buộc, xung đột cổng, lỗi thiếu dependencies, crash khi khởi động (Exit code $\ne 0$).
3. **Cấp 3: Adversarial Test Suite Gate**:
   - Công cụ: `pytest -v`, `vitest run`, `jest`.
   - Mục tiêu: Bắt các assertion failures, unhandled exceptions, race condition, timeout khi chạy test cases kịch bản biên và kịch bản lỗi do `@test_generator` sinh ra.
4. **Cấp 4: Security Audit Gate**:
   - Công cụ: Regex secret scanner, Bandit, Trivy, Strix.
   - Mục tiêu: Bắt rò rỉ API key, private key trong code; vi phạm quyền non-root; các lỗ hổng injection nguy hiểm.
5. **Cấp 5: Triad Review Gate**:
   - Công cụ: `@review_triad` 3 Judges Scorecard.
   - Mục tiêu: Bắt các vi phạm tiêu chuẩn thiết kế: cấm nền `#FFFFFF` toàn trang, vi phạm Zero-Annotation (thừa chú thích rác dưới biểu đồ), độ bão hòa $> 75\%$, thiếu 1:1 skeleton loader, cấu trúc code quá phức tạp ($CC > 10$).

---

### 3.2. Cơ Chế Thu Giữ & Lọc Nhiễu Log (Sanitized Diagnostic Extraction)

Khi container test trả về exit code thất bại, module `DiagnosticParser` thực hiện quy trình chuẩn hóa:
1. **ANSI Code Stripping**: Sử dụng biểu thức chính quy `\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])` để loại bỏ 100% các ký tự định dạng màu của terminal.
2. **Framework Noise Suppression**: Loại bỏ toàn bộ stack frame thuộc `site-packages/`, `/usr/lib/`, `node_modules/`, chỉ giữ lại stack frame thuộc cây thư mục dự án (`src/`, `app/`, `tests/`).
3. **Anchor Window Selection**: Định vị vị trí dòng ném ngoại lệ chính xác (`File "<file>", line <line>`), trích xuất đúng 12 dòng trước và 12 dòng sau (tổng cộng 25 dòng code ngữ cảnh).
4. **Failure Signal Categorization**: Phân loại lỗi thành một trong các nhóm: `SYNTAX_ERROR`, `TYPE_MISMATCH`, `RUNTIME_CRASH`, `ASSERTION_FAILED`, `TIMEOUT`, `SECURITY_VIOLATION`, `TRIAD_REJECTED`.

---

### 3.3. Quy Trình Vòng Lặp Tự Lành (Self-Healing Mechanics)

Quy trình tự lành diễn ra tuần tự, khép kín và tự động hoàn toàn:

```
[MÃ NGUỒN CỦA IMPLEMENTER]
         │
         ▼
[TEST GENERATOR SINH SUITE]
         │
         ▼
[DOCKER QA RUNNER THỰC THI]
         │
         ├──► [FAIL] ──► [PARSER TRÍCH XUẤT STACK TRACE & LINE]
         │                      │
         │                      ▼
         │             [ĐÓNG GÓI STRUCTURED FEEDBACK TICKET]
         │                      │
         │                      ▼
         │             [BƠM VÉ VÀO PROMPT CỦA IMPLEMENTER]
         │                      │
         │                      ▼
         │             [IMPLEMENTER SỬA MÃ (SELF-FIX)]
         │                      │
         │                      └──► [QUAY LẠI CHẠY DOCKER RUNNER]
         │
         └──► [PASS 100%]
                 │
                 ▼
     [TRIAD REVIEW ĐÁNH GIÁ 3 TRỤ CỘT]
                 │
                 ├──► [REJECTED] ──► [TẠO REVISION TICKET] ──► [IMPLEMENTER SỬA]
                 │
                 └──► [APPROVED] ──► [ATOMIC GIT COMMIT]
```

---

### 3.4. Bộ Ngắt Mạch & Chống Lặp Vô Tận (Circuit Breaker Mechanics)

Để ngăn chặn tuyệt đối tình trạng lãng phí token, bùng nổ chi phí hoặc sa vào bẫy lặp vô tận (infinite hallucination loops), hệ thống kích hoạt **3 Lớp Phòng Vệ Cứng**:

#### 1. Giới Hạn Vòng Lặp Cứng (Max Iterations Guard)
- Mỗi tác vụ nguyên tử được gán ngân sách tối đa **3 lần lặp tự sửa** (`iteration <= 3`).
- Nếu đến lần lặp thứ 3 mà bài test vẫn thất bại hoặc Hội đồng Triad vẫn từ chối $\rightarrow$ **KÍCH HOẠT NGẮT MẠCH NGAY LẬP TỨC (`CIRCUIT_TRIPPED`)**.

#### 2. Bộ Nhận Diện Dao Động Mã Nguồn Đa Ngôn Ngữ & Phát Hiện Chu Trình Sớm (Multi-Language Cycle & Oscillation Detector)
- **Hóa Giải Giới Hạn Của Module `ast` Python**: Module `ast` chuẩn của Python chỉ phân tích được cú pháp file `.py`. Đối với 11 kiểu dự án đa ngôn ngữ (`.ts`, `.tsx`, `.js`, `.prisma`, `.sql`, `.go`, `.rs`, `.json`, `.yaml`), gọi `ast.parse` sẽ gây `SyntaxError` làm sập chính bộ ngắt mạch.
- **Thuật Toán Băm Chuẩn Hóa Phân Luồng (Dual-Engine Hashing)**:
  1. *Đối với tệp Python (`.py`)*:
     $$\text{FileHash}(f) = \text{SHA256}(\text{ast.dump}(\text{ast.parse}(\text{code})))$$
  2. *Đối với tệp Đa Ngôn Ngữ (`.ts`, `.tsx`, `.prisma`, `.sql`, `.go`, `.rs`, `.json`, `.yaml`)*:
     Sử dụng **Normalized Content Hash**:
     - Lọc bỏ comments (các dòng `//`, `/* ... */`, `#`, `--`).
     - Chuẩn hóa khoảng trắng và ngắt dòng (`\s+` $\rightarrow$ khoảng trắng đơn `' '`).
     - Tính `SHA256` trên chuỗi token đã chuẩn hóa.
  3. *Tác vụ sửa nhiều tệp (Multi-file task scope $\le 3$ files)*:
     Mã băm vòng lặp là mã băm tổng hợp có sắp xếp:
     $$\text{CompositeHash}_k = \text{SHA256}\left(\sum_{f \in \text{sorted(files)}} \text{FileHash}(f)\right)$$
- **Phát Hiện Chu Trình Sớm Từ Lần 2 (Early Cycle Detection Starting from Loop 2)**:
  Thay vì chờ đến lần 3, thuật toán kiểm tra tính thuộc về tập lịch sử mã băm ở **ngay Lần 2**:
  $$\text{CompositeHash}_k \in \{\text{CompositeHash}_0, \text{CompositeHash}_1, \dots, \text{CompositeHash}_{k-1}\}$$
  Nếu ở Lần 2 mà LLM hoàn nguyên mã về trạng thái ban đầu ($k=0$) hoặc không sửa gì ($k=1$) $\rightarrow$ **Ngắt mạch khẩn cấp ngay tại Lần 2**, tiết kiệm tối thiểu 1 vòng gọi LLM và 1 lần chạy Docker test tốn kém.

#### 3. Bộ Bảo Vệ Chống Suy Thoái & Đồng Bộ Ngữ Cảnh Khi Rollback (Anti-Regression & Context Resync)
- Hệ thống theo dõi danh sách các test cases đã PASS ở vòng trước.
- Nếu phiên bản sửa đổi mới làm **FAIL** một test case vốn dĩ đã từng PASS trước đó:
  - Gắn nhãn `REGRESSION_ALERT`.
  - Tự động hoàn nguyên (git checkout / revert) về checkpoint ổn định gần nhất trước khi áp dụng bản vá khác.
- **Đồng Bộ Hóa Ngữ Cảnh Sau Rollback (Context Resynchronization)**: Khi kích hoạt rollback, `StructuredFeedbackTicket` bắt buộc đính kèm snapshot mã nguồn thực tế trên đĩa *sau khi hoàn nguyên* và đánh dấu chỉ dẫn vị trí dòng chính xác, ngăn chặn triệt để tình trạng Implementer nhận chỉ dẫn sai lệch với file trên đĩa (loại bỏ hoàn toàn ảo giác và xung đột diff).

#### 4. Quy Trình Leo Thang (Escalation to Lead / Human Protocol)
Khi Circuit Breaker bị giật ngắt (`CIRCUIT_BREAKER_TRIPPED`):
1. Đóng băng tác vụ và lưu toàn bộ trạng thái vào tệp `.agents/debug/escalation_[taskId].md`.
2. Tạo báo cáo giải trình sự cố gồm: các lần thử sửa, diff so sánh giữa các lần, log lỗi dai dẳng, và lý do bất đồng tiêu chuẩn.
3. Gửi cảnh báo ưu tiên cao nhất về cho Tech Lead / User để can thiệp định hướng kiến trúc.

---

## 4. SƠ ĐỒ TUẦN TỰ & MÁY TRẠNG THÁI HỆ THỐNG (PRODUCTION-GRADE MERMAID)

### 4.1. Sơ Đồ Tuần Tự Toàn Vòng Đời (Comprehensive Sequence Diagram)

Sơ đồ thể hiện đầy đủ chu trình từ khi tiếp nhận yêu cầu, phân rã DAG, ký duyệt hợp đồng, thi công, sinh test phản biện, chạy container, tự sửa lỗi, thẩm định Triad đến khi commit:

```mermaid
sequenceDiagram
    autonumber
    actor User as Người Dùng / Tech Lead
    participant Orch as Lead Orchestrator
    participant Arch as System Architect
    participant Impl as Specialist Implementer<br/>(DB / Backend / Frontend)
    participant TestGen as Auto-Test Generator<br/>(Adversarial QA)
    participant DockerQA as Docker QA Runner<br/>(Container Engine)
    participant Triad as Review Triad Council<br/>(Code, UI/UX, Sec)

    Note over User,Orch: GIAI ĐOẠN 1: KHỞI TẠO & PHÂN RÃ WBS
    User->>Orch: Yêu cầu tính năng mới (Feature Spec Request)
    activate Orch
    Orch->>Orch: Phân rã WBS -> Sinh TaskDAG (.agents/specs/.../dag.json)
    Orch->>Arch: Yêu cầu thiết kế Hợp đồng Dữ liệu (Contract Request)
    activate Arch
    Arch->>Arch: Thiết kế types.ts, openapi.yaml, DB DDL
    Arch-->>Orch: Ký duyệt & Khóa Hợp Đồng (Contract Frozen Sign-Off)
    deactivate Arch

    Note over Orch,Triad: GIAI ĐOẠN 2: THI CÔNG NGUYÊN TỬ & TỰ SINH TEST (DAG LOOP)
    loop Cho Từng Atomic Task trong DAG (15-Minute Rule: <= 3 files)
        Orch->>Impl: Dispatch Task kèm Task Spec & Frozen Contract
        activate Impl
        Impl->>Impl: Thi công mã nguồn (Zero-Annotation, ENV-first, Anti-Glare #F8..)
        Impl-->>Orch: Nộp mã nguồn hoàn thành (Git Diff)
        deactivate Impl

        Orch->>TestGen: Yêu cầu sinh test phản biện (Generate Adversarial Tests)
        activate TestGen
        TestGen->>TestGen: Sinh Unit, Edge-Cases, BVA, Failure Paths, Idempotency tests
        TestGen-->>Orch: Bàn giao bộ test suites (tests/test_*.py)
        deactivate TestGen

        Note over Orch,DockerQA: GIAI ĐOẠN 3: CONTAINER TESTING & VÒNG LẶP TỰ LÀNH
        loop Vòng Lặp Tự Lành (Self-Healing Loop: Max 3 Iterations)
            Orch->>DockerQA: Khởi chạy test trong Container cô lập (10001:10001)
            activate DockerQA
            DockerQA->>DockerQA: Thực thi container & Thu giữ Stdout/Stderr
            
            alt Kiểm thử THẤT BẠI (Exit Code != 0 hoặc Test Fail)
                DockerQA->>DockerQA: Diagnostic Parser: Lọc ANSI, Trích xuất 25 dòng Stack Trace
                DockerQA-->>Orch: Trả về StructuredFeedbackTicket (JSON)
                deactivate DockerQA
                
                alt Vượt Quá 3 Lần Lặp HOẶC Phát Hiện AST Flip-Flop
                    Orch->>Orch: GIẬT CẦU CHÌ BẢO VỆ (Trip Circuit Breaker)
                    Orch->>User: Xuất báo cáo Escalation & Đóng băng task
                else Còn trong ngân sách lặp (Iteration <= 3)
                    Orch->>Impl: Bơm StructuredFeedbackTicket yêu cầu tự sửa (Self-Fix)
                    activate Impl
                    Impl->>Impl: Phân tích nguyên nhân gốc & Sửa mã nguồn
                    Impl-->>Orch: Nộp bản sửa đổi mã (Revised Code Diff)
                    deactivate Impl
                end
            else Kiểm thử THÀNH CÔNG (100% Tests PASS)
                DockerQA-->>Orch: Trả về DockerExecutionReport (100% PASS)
                deactivate DockerQA

                Note over Orch,Triad: GIAI ĐOẠN 4: HỘI ĐỒNG REVIEW TRIAD THẨM ĐỊNH
                Orch->>Triad: Chuyển giao Git Diff, Test Evidence, UI Renderings
                activate Triad
                par Thẩm Định Độc Lập 3 Trụ Cột
                    Triad->>Triad: Thẩm phán 1: Code Quality, SOLID, Typing, Contracts
                and
                    Triad->>Triad: Thẩm phán 2: UI/UX Anti-Glare (#F8..), Zero-Annotation, Skeleton
                and
                    Triad->>Triad: Thẩm phán 3: OWASP, Secret Leaks, Non-Root Container
                end
                Triad->>Triad: Tính tổng điểm đồng thuận & Quét Blockers

                alt Thẩm Định THẤT BẠI (Score < 85 HOẶC Count(Blockers) > 0)
                    Triad-->>Orch: Bảng điểm REJECTED kèm Remediation Action Items
                    Orch->>Impl: Yêu cầu sửa đổi chuẩn Triad
                    activate Impl
                    Impl->>Impl: Tinh chỉnh mã nguồn theo phản hồi Triad
                    Impl-->>Orch: Nộp bản tinh chỉnh
                    deactivate Impl
                else Thẩm Định THÀNH CÔNG (Score >= 85 VÀ 0 Blocker)
                    Triad-->>Orch: Cấp Chứng Nhận Phê Duyệt (APPROVED Scorecard)
                    deactivate Triad
                    Orch->>Orch: Tạo Atomic Git Commit (Conventional Commit)
                    Orch->>Orch: Cập nhật tiến độ task [x] vào tasks.md
                end
            end
        end
    end

    Note over Orch,User: GIAI ĐOẠN 5: HOÀN TẤT & BÀN GIAO SẢN PHẨM
    Orch->>User: Xuất walkthrough.md & Bàn giao tính năng hoàn hảo!
    deactivate Orch
```

---

### 4.2. Sơ Đồ Máy Trạng Thái Của Tác Vụ (Task Lifecycle State Machine)

Mỗi atomic task di chuyển qua các trạng thái hữu hạn được bảo vệ bởi các điều kiện chuyển trạng thái nghiêm ngặt:

```mermaid
stateDiagram-v2
    [*] --> PENDING : Tiếp nhận bài toán & Lập WBS

    state "Giai Đoạn Chuẩn Bị" as PrepPhase {
        PENDING --> SPECIFIED : Orchestrator tạo WBS DAG
        SPECIFIED --> CONTRACT_FROZEN : Architect ký duyệt Hợp Đồng
    }

    state "Giai Đoạn Thi Công & Kiểm Thử" as ExecPhase {
        CONTRACT_FROZEN --> IMPLEMENTING : Dispatch tới Specialist Implementer
        IMPLEMENTING --> TEST_GEN : Code nộp, chuyển sang Red-Team QA
        TEST_GEN --> CONTAINER_RUNNING : Bộ test suites sẵn sàng
    }

    state "Giai Đoạn Phản Hồi & Thẩm Định" as EvalPhase {
        CONTAINER_RUNNING --> DIAGNOSTIC_PARSING : Container hoàn tất thực thi
        
        DIAGNOSTIC_PARSING --> SELF_HEALING : Tests FAIL & Iteration < 3 & No Flip-Flop
        SELF_HEALING --> IMPLEMENTING : Bơm StructuredFeedbackTicket để tự sửa mã
        
        DIAGNOSTIC_PARSING --> CIRCUIT_TRIPPED : Iteration >= 3 HOẶC AST Oscillation
        
        DIAGNOSTIC_PARSING --> TRIAD_REVIEW : 100% Tests PASS
        
        TRIAD_REVIEW --> SELF_HEALING : (Score < 85 HOẶC Có Blocker) & Iteration < 3
        TRIAD_REVIEW --> CIRCUIT_TRIPPED : (Score < 85 HOẶC Có Blocker) & Iteration >= 3
        TRIAD_REVIEW --> VERIFIED : Score >= 85 & 0 Blocker
    }

    state "Giai Đoạn Đóng Gói" as FinalPhase {
        VERIFIED --> COMMITTED : Atomic Git Commit thành công
        COMMITTED --> NEXT_TASK_EVAL : Đánh dấu [x] trong tasks.md
        
        NEXT_TASK_EVAL --> IMPLEMENTING : Còn task chưa hoàn thành trong DAG
        NEXT_TASK_EVAL --> COMPLETED : Toàn bộ DAG hoàn thành 100%
    }

    CIRCUIT_TRIPPED --> ESCALATED_TO_HUMAN : Đóng băng & Xuất Escalation Ticket
    ESCALATED_TO_HUMAN --> [*] : Chờ Tech Lead xử lý
    COMPLETED --> [*] : Xuất walkthrough.md & Bàn giao
```

---

## 5. ĐẶC TẢ DATA CONTRACTS & JSON SCHEMAS CHUẨN MỰC (FORMAL SCHEMAS)

Toàn bộ hệ thống giao tiếp qua các cấu trúc dữ liệu JSON Schema Draft-07 chuẩn hóa, loại bỏ hoàn toàn sự nhập nhằng của ngôn ngữ tự nhiên.

### 5.1. Schema Đồ Thị Phụ Thuộc Tác Vụ (`TaskDAGSchema`)
Lưu tại `.agents/specs/[feature]/dag.json`:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TaskDAGSchema",
  "description": "Đặc tả cấu trúc Đồ thị phụ thuộc tác vụ nguyên tử do Lead Orchestrator quản lý",
  "type": "object",
  "required": ["feature", "version", "schemaVersion", "totalEstimatedMinutes", "tasks"],
  "additionalProperties": false,
  "properties": {
    "feature": { "type": "string", "pattern": "^[a-z0-9_-]+$" },
    "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
    "schemaVersion": { "type": "string", "enum": ["1.0.0"] },
    "totalEstimatedMinutes": { "type": "integer", "maximum": 480 },
    "tasks": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": [
          "taskId",
          "title",
          "assignedAgent",
          "dependencies",
          "fileScope",
          "estimatedMinutes",
          "verificationGate"
        ],
        "additionalProperties": false,
        "properties": {
          "taskId": { "type": "string", "pattern": "^T[0-9]{3}$" },
          "title": { "type": "string", "minLength": 5, "maxLength": 120 },
          "assignedAgent": {
            "type": "string",
            "enum": [
              "@architect",
              "@database",
              "@backend",
              "@frontend",
              "@test_generator",
              "@docker_runner",
              "@review_triad"
            ]
          },
          "dependencies": {
            "type": "array",
            "items": { "type": "string", "pattern": "^T[0-9]{3}$" }
          },
          "fileScope": {
            "type": "array",
            "minItems": 1,
            "maxItems": 3,
            "items": { "type": "string" },
            "description": "Ràng buộc nghiêm ngặt: Mỗi atomic task chỉ được sửa tối đa 3 files"
          },
          "estimatedMinutes": { "type": "integer", "maximum": 15 },
          "verificationGate": {
            "type": "object",
            "required": ["testCommand", "expectedExitCode"],
            "additionalProperties": false,
            "properties": {
              "testCommand": { "type": "string" },
              "expectedExitCode": { "type": "integer", "enum": [0] }
            }
          }
        }
      }
    }
  }
}
```

---

### 5.2. Schema Báo Cáo Thực Thi Container (`DockerExecutionReportSchema`)
Lưu tại `.agents/specs/[feature]/diagnostics/docker_run_[runId].json`:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "DockerExecutionReportSchema",
  "description": "Báo cáo thực thi kiểm thử trong container do Docker QA Runner trích xuất",
  "type": "object",
  "required": [
    "runId",
    "taskId",
    "timestamp",
    "containerConfig",
    "exitCode",
    "durationSeconds",
    "testSummary",
    "diagnostics"
  ],
  "additionalProperties": false,
  "properties": {
    "runId": { "type": "string", "pattern": "^RUN-[A-Z0-9_-]+$" },
    "taskId": { "type": "string", "pattern": "^T[0-9]{3}$" },
    "timestamp": { "type": "string", "format": "date-time" },
    "containerConfig": {
      "type": "object",
      "required": ["user", "workingDir", "networkMode", "portsBound"],
      "additionalProperties": false,
      "properties": {
        "user": { "type": "string", "enum": ["10001:10001"], "description": "Bắt buộc non-root appuser" },
        "workingDir": { "type": "string", "default": "/app" },
        "networkMode": { "type": "string" },
        "portsBound": {
          "type": "array",
          "items": { "type": "string" }
        }
      }
    },
    "exitCode": { "type": "integer" },
    "durationSeconds": { "type": "number", "minimum": 0 },
    "testSummary": {
      "type": "object",
      "required": ["total", "passed", "failed", "skipped", "coveragePercent"],
      "additionalProperties": false,
      "properties": {
        "total": { "type": "integer", "minimum": 0 },
        "passed": { "type": "integer", "minimum": 0 },
        "failed": { "type": "integer", "minimum": 0 },
        "skipped": { "type": "integer", "minimum": 0 },
        "coveragePercent": { "type": "number", "minimum": 0, "maximum": 100 }
      }
    },
    "diagnostics": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "testCaseIdentifier",
          "culpritFile",
          "culpritLine",
          "errorCategory",
          "errorMessage",
          "sanitizedTraceback"
        ],
        "additionalProperties": false,
        "properties": {
          "testCaseIdentifier": { "type": "string" },
          "culpritFile": { "type": "string" },
          "culpritLine": { "type": "integer" },
          "errorCategory": {
            "type": "string",
            "enum": [
              "SYNTAX_ERROR",
              "TYPE_MISMATCH",
              "RUNTIME_CRASH",
              "ASSERTION_FAILED",
              "TIMEOUT",
              "SECURITY_VIOLATION"
            ]
          },
          "errorMessage": { "type": "string" },
          "sanitizedTraceback": {
            "type": "string",
            "description": "Tối đa 25 dòng code được cắt lọc, triệt tiêu ANSI và frame thư viện"
          }
        }
      }
    }
  }
}
```

---

### 5.3. Schema Vé Phản Hồi Tự Sửa Lỗi (`StructuredFeedbackTicketSchema`)
Lưu tại `.agents/specs/[feature]/diagnostics/ticket_[iteration].json`:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "StructuredFeedbackTicketSchema",
  "description": "Vé lỗi có cấu trúc dùng để hướng dẫn Implementer tự sửa lỗi khép kín",
  "type": "object",
  "required": [
    "ticketId",
    "feature",
    "taskId",
    "iteration",
    "maxIterations",
    "failureLevel",
    "astHash",
    "culprits",
    "diagnostics",
    "remediationGuidance"
  ],
  "additionalProperties": false,
  "properties": {
    "ticketId": { "type": "string", "pattern": "^TKT-[A-Z0-9_-]+-REV[0-9]+$" },
    "feature": { "type": "string" },
    "taskId": { "type": "string", "pattern": "^T[0-9]{3}$" },
    "iteration": { "type": "integer", "minimum": 1, "maximum": 3 },
    "maxIterations": { "type": "integer", "enum": [3] },
    "failureLevel": {
      "type": "string",
      "enum": [
        "LEVEL_1_SYNTAX_TYPE",
        "LEVEL_2_COMPILATION_RUNTIME",
        "LEVEL_3_TEST_ASSERTION",
        "LEVEL_4_SECURITY_AUDIT",
        "LEVEL_5_TRIAD_REJECTED"
      ]
    },
    "astHash": { "type": "string", "pattern": "^[a-f0-9]{64}$", "description": "Dùng để phát hiện cycle/flip-flop đa ngôn ngữ" },
    "culprits": {
      "type": "array",
      "description": "Danh sách các vị trí phát sinh lỗi (hỗ trợ nhiều lỗi/tệp trong multi-file build/test)",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["filePath", "lineNumber", "symbolName"],
        "additionalProperties": false,
        "properties": {
          "filePath": { "type": "string" },
          "lineNumber": { "type": "integer" },
          "symbolName": { "type": "string" },
          "errorMessage": { "type": "string" }
        }
      }
    },
    "culprit": {
      "type": "object",
      "description": "Điểm lỗi trọng tâm (giữ để tương thích ngược)",
      "required": ["filePath", "lineNumber", "symbolName"],
      "additionalProperties": false,
      "properties": {
        "filePath": { "type": "string" },
        "lineNumber": { "type": "integer" },
        "symbolName": { "type": "string" }
      }
    },
    "diagnostics": {
      "type": "object",
      "required": [
        "errorType",
        "conciseMessage",
        "reproductionCommand",
        "anchorCodeSnippet",
        "rootCauseInference"
      ],
      "additionalProperties": false,
      "properties": {
        "errorType": { "type": "string" },
        "conciseMessage": { "type": "string" },
        "reproductionCommand": { "type": "string" },
        "anchorCodeSnippet": { "type": "string" },
        "rootCauseInference": { "type": "string" }
      }
    },
    "remediationGuidance": {
      "type": "array",
      "minItems": 1,
      "items": { "type": "string" },
      "description": "Các bước chỉ dẫn sửa mã cụ thể, nghiêm cấm sửa hợp đồng dữ liệu"
    }
  }
}
```

---

### 5.4. Schema Bảng Điểm Thẩm Định Hội Đồng Triad (`TriadReviewScorecardSchema`)
Lưu tại `.agents/specs/[feature]/reviews/review_[taskId].json`:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TriadReviewScorecardSchema",
  "description": "Bảng điểm thẩm định độc lập 3 trụ cột của Hội đồng Review Triad",
  "type": "object",
  "required": [
    "taskId",
    "feature",
    "verdict",
    "overallScore",
    "passingThreshold",
    "judges",
    "blockers"
  ],
  "additionalProperties": false,
  "properties": {
    "taskId": { "type": "string", "pattern": "^T[0-9]{3}$" },
    "feature": { "type": "string" },
    "verdict": { "type": "string", "enum": ["APPROVED", "REJECTED_NEEDS_REVISION"] },
    "overallScore": { "type": "number", "minimum": 0, "maximum": 100 },
    "passingThreshold": { "type": "integer", "enum": [85] },
    "judges": {
      "type": "object",
      "required": ["codeQualityJudge", "uiuxAntiGlareJudge", "securityJudge"],
      "additionalProperties": false,
      "properties": {
        "codeQualityJudge": {
          "type": "object",
          "required": [
            "score",
            "cyclomaticComplexityMax",
            "typeSafetyVerdict",
            "contractCompliance",
            "remarks"
          ],
          "additionalProperties": false,
          "properties": {
            "score": { "type": "number", "minimum": 0, "maximum": 100 },
            "cyclomaticComplexityMax": { "type": "integer" },
            "typeSafetyVerdict": { "type": "string", "enum": ["PASS", "FAIL"] },
            "contractCompliance": { "type": "string", "enum": ["PASS", "FAIL"] },
            "remarks": { "type": "string" }
          }
        },
        "uiuxAntiGlareJudge": {
          "type": "object",
          "required": [
            "score",
            "zeroAnnotationCheck",
            "antiGlareCanvasCheck",
            "saturationCheck",
            "skeletonLoaderCheck",
            "remarks"
          ],
          "additionalProperties": false,
          "properties": {
            "score": { "type": "number", "minimum": 0, "maximum": 100 },
            "zeroAnnotationCheck": {
              "type": "string",
              "enum": ["PASS", "FAIL", "N/A"],
              "description": "PASS khi không có chú thích rác dưới card/chart"
            },
            "antiGlareCanvasCheck": {
              "type": "string",
              "enum": ["PASS", "FAIL", "N/A"],
              "description": "PASS khi nền canvas là #F8F9FA hoặc tương đương, cấm #FFFFFF toàn màn hình"
            },
            "saturationCheck": {
              "type": "string",
              "enum": ["PASS", "FAIL", "N/A"],
              "description": "PASS khi Saturation <= 75%"
            },
            "skeletonLoaderCheck": {
              "type": "string",
              "enum": ["PASS", "FAIL", "N/A"],
              "description": "PASS khi có skeleton 1:1 cho async loading"
            },
            "remarks": { "type": "string" }
          }
        },
        "securityJudge": {
          "type": "object",
          "required": [
            "score",
            "secretLeakScan",
            "owaspScan",
            "nonRootContainerCompliance",
            "remarks"
          ],
          "additionalProperties": false,
          "properties": {
            "score": { "type": "number", "minimum": 0, "maximum": 100 },
            "secretLeakScan": { "type": "string", "enum": ["CLEAN", "LEAK_FOUND"] },
            "owaspScan": { "type": "string", "enum": ["CLEAN", "VULNERABILITY_FOUND"] },
            "nonRootContainerCompliance": { "type": "string", "enum": ["PASS", "FAIL"] },
            "remarks": { "type": "string" }
          }
        }
      }
    },
    "blockers": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["category", "issue", "culpritFile", "culpritLine", "requiredAction"],
        "additionalProperties": false,
        "properties": {
          "category": { "type": "string", "enum": ["CODE", "UIUX", "SECURITY", "CONTRACT"] },
          "issue": { "type": "string" },
          "culpritFile": { "type": "string" },
          "culpritLine": { "type": "integer" },
          "requiredAction": { "type": "string" }
        }
      }
    }
  }
}
```

---

## 6. ĐẶC TẢ KỸ THUẬT CHO SKILL MỚI `.agents/skills/speckit.auto-loop/`

### 6.1. Cấu Trúc Thư Mục Skill Đầy Đủ

Skill `speckit.auto-loop` được đóng gói độc lập theo chuẩn Antigravity/bro-skills:

```
.agents/skills/speckit.auto-loop/
├── SKILL.md                            # Bản hướng dẫn định tuyến & quy chuẩn vận hành skill
├── schemas/                            # 4 JSON Schemas Draft-07 chuẩn hóa
│   ├── task_dag.json                   # TaskDAGSchema
│   ├── docker_report.json              # DockerExecutionReportSchema
│   ├── feedback_ticket.json            # StructuredFeedbackTicketSchema
│   └── review_scorecard.json           # TriadReviewScorecardSchema
├── scripts/                            # Kịch bản tự động hóa Python chuẩn (Zero external deps)
│   ├── dag_engine.py                   # Bộ giải quyết và điều phối DAG phụ thuộc
│   ├── docker_qa_harness.py            # Chạy test trong container non-root, lấy exit code
│   ├── diagnostic_parser.py            # Khử mã ANSI, trích xuất 25 dòng stack trace
│   └── circuit_breaker.py              # Đếm vòng lặp, kiểm tra hash đa ngôn ngữ & early cycle, rollback
└── templates/                          # Mẫu tài liệu artifact
    ├── escalation_report.md            # Báo cáo leo thang khi ngắt mạch
    └── walkthrough_template.md         # Báo cáo hoàn thành bàn giao
```

---

### 6.2. Đặc Tả Nội Dung File `SKILL.md`

Dưới đây là nội dung hoàn chỉnh của file `SKILL.md` dành cho `speckit.auto-loop`:

```markdown
---
name: speckit.auto-loop
description: Điều phối chu trình phát triển phần mềm tự trị khép kín (Autonomous Multi-Agent Dev Loop). Tự động phân rã WBS DAG, khóa Data Contracts, thi công theo 15-Minute Rule, tự sinh kiểm thử phản biện (Adversarial QA), thực thi kiểm thử trong Docker container non-root, thẩm định chéo qua Hội đồng Review Triad (Chất lượng, UI/UX Anti-Glare, Bảo mật), và tự động lặp sửa lỗi khép kín (Self-Healing) cho đến khi đạt 100% tests PASS và điểm số >= 85/100.
parameters:
  feature:
    type: string
    description: Tên định danh tính năng hoặc thư mục đặc tả trong .agents/specs/
    required: true
  max_iterations:
    type: integer
    description: Số vòng lặp tự sửa lỗi tối đa cho mỗi tác vụ nguyên tử (mặc định: 3)
    default: 3
  non_root_uid:
    type: string
    description: UID/GID chạy container kiểm thử (mặc định: 10001:10001)
    default: "10001:10001"
---

# speckit.auto-loop — Autonomous Multi-Agent Dev Studio

## QUY TRÌNH VẬN HÀNH 6 BƯỚC BẮT BUỘC:

### Bước 1: WBS DAG & Đóng Băng Hợp Đồng (Contract Freeze)
- Phân tích `spec.md`, phân rã thành các atomic tasks ($\le 15$ phút, $\le 3$ files).
- Giao `@architect` thiết lập `types.ts`, schemas, DDL trong `.agents/specs/[feature]/contracts/`.
- Ký duyệt đóng băng hợp đồng. Cấm tự ý sửa đổi khi đã ký.

### Bước 2: Phân Bổ Thi Công Chuyên Biệt (Specialist Dispatch)
- Lấy task sẵn sàng đầu tiên theo thứ tự topo của DAG.
- Dispatch tới `@database`, `@backend`, hoặc `@frontend`.
- Frontend tuân thủ nghiêm ngặt: Nền canvas dịu mắt (`#F8F9FA`), cấm `#FFFFFF` toàn canvas, cấm chữ `#000000`, saturation $\le 75\%$, Zero-Annotation (không chú thích rác dưới biểu đồ), 1:1 Skeleton loader.

### Bước 3: Sinh Kiểm Thử Phản Biện (Adversarial QA Test Generation)
- Chuyển giao git diff cho `@test_generator`.
- Tự động sinh test bao phủ: Happy path, Boundary value, Failure paths, và Idempotency/Race conditions.

### Bước 4: Thực Thi Kiểm Thử Container Cô Lập (Docker QA Execution)
- `@docker_runner` khởi chạy container: `docker compose run --rm --no-deps test-runner`.
- Bắt buộc chạy non-root `10001:10001`, cấu hình cổng ENV-first.
- Bắt exit code, thu giữ stdout/stderr.

### Bước 5: Đánh Chặn Thất Bại & Vòng Lặp Tự Lành (Self-Healing Loop)
- Nếu exit code $\ne 0$ hoặc test fail:
  1. `diagnostic_parser.py` lọc bỏ ANSI, trích xuất 25 dòng stack trace.
  2. Tạo `StructuredFeedbackTicket`.
  3. Kiểm tra Circuit Breaker (Lặp $\le 3$, phát hiện chu trình sớm từ Vòng 2, băm đa ngôn ngữ AST/Normalized Content Hash).
  4. Trả vé lỗi cho Implementer tự sửa mã (quay lại Bước 4).
- Nếu 100% tests PASS: Chuyển sang Bước 6.

### Bước 6: Thẩm Định Hội Đồng Review Triad & Commit
- Hội đồng 3 thẩm phán chấm điểm: Code Quality (40%), UI/UX Anti-Glare (30%), Security (30%). Tác vụ non-UI tự động nhận full credit 100/100 cho UIUX hoặc tái phân bổ trọng số động.
- Ngưỡng đạt: $\text{OverallScore} \ge 85$ VÀ 0 Blocker.
- Nếu không đạt (Score < 85 hoặc có Blocker):
  * Nếu Iteration < 3: Tạo vé sửa đổi Triad, quay lại tự sửa.
  * Nếu Iteration >= 3: Kích hoạt `CIRCUIT_TRIPPED`, xuất báo cáo leo thang lên Tech Lead.
- Nếu đạt: Thực hiện Atomic Git Commit và chuyển sang task tiếp theo trong DAG.
```

---

### 6.3. Chiến Lược Bảo Vệ Cửa Sổ Ngữ Cảnh LLM & Token Economy (Context Guard Strategy)

Một trong những nguyên nhân hàng đầu khiến các vòng lặp tự trị thất bại là **Cạn kiệt ngữ cảnh (Context Bleed)** khi log lỗi hoặc toàn bộ code dự án bị nhồi nhét liên tục vào bộ nhớ hội thoại. Bản thiết kế áp dụng **4 Cơ Chế Bảo Vệ**:

1. **Mô Hình Cô Lập Vi Ngữ Cảnh (Micro-Context Isolation)**:
   - Các Subagent chạy ở các luồng ngữ cảnh độc lập hoàn toàn.
   - Khi gọi `@backend`, agent này chỉ nhận duy nhất: Mô tả task hiện tại + Frozen Contract liên quan + Đường dẫn file cần sửa.
   - Toàn bộ lịch sử thảo luận dài hàng trăm tin nhắn của `@frontend` hay các phiên họp trước đó **không bao giờ được nạp vào context của `@backend`**.
2. **Nén Log & Cắt Khung Ngăn Xếp (Diagnostic Truncation Window)**:
   - Một lần chạy test thất bại có thể xả ra 5,000 dòng log (bao gồm thông tin tải thư viện, warning không liên quan).
   - Bộ lọc `DiagnosticParser` cắt bỏ 99% lượng log này, chỉ giữ lại **25 dòng mã nguồn quan trọng nhất** quanh điểm lỗi và đưa vào `StructuredFeedbackTicket`. Lượng token tiêu tốn cho mỗi phản hồi lỗi chỉ chiếm $\approx 350 - 500$ tokens.
3. **Giao Tiếp Bằng Tệp Bền Vững Trên Đĩa (Artifact-Driven State Persistence)**:
   - Trạng thái hệ thống được lưu hoàn toàn trên đĩa (`.agents/specs/[feature]/`).
   - Nếu tiến trình bị gián đoạn hoặc cần khởi động lại, Orchestrator chỉ cần đọc lại `dag.json` và `tasks.md` mà không cần khôi phục lại toàn bộ lịch sử hội thoại trước đó.
4. **Thẩm Định Dựa Trên Git Diff (Diff-Only Review Payloads)**:
   - Khi Hội đồng Review Triad chấm bài, Implementer chỉ nộp Git Diff (`git diff -U5`) của các dòng mã thay đổi, không nạp toàn bộ nội dung của hàng chục file mã nguồn.

---

### 6.4. Đặc Tả Thực Thi Docker Container An Toàn

Nhằm tuân thủ tuyệt đối **Docker-First Policy** và Hiến chương (§1, §2):

```yaml
# Mẫu docker-compose.test.yml do Docker QA Runner điều phối
version: '3.8'

services:
  test-runner:
    build:
      context: .
      dockerfile: Dockerfile
    image: bro-skills-test-runner:latest
    user: "10001:10001"                  # Non-root appuser bắt buộc
    working_dir: /app
    environment:
      - NODE_ENV=test
      - PYTHONUNBUFFERED=1
      - APP_PORT=${TEST_PORT:-8085}      # Cổng động ENV-first
      - CI=true
    volumes:
      - .:/app:ro                        # Mount read-only đối với mã nguồn gốc
      - /app/.agents                     # Volume tạm thời
      - /app/node_modules                # Giữ container dependencies
      - /app/.pytest_cache
    read_only: false                     # Cho phép ghi vào tmpfs nếu cần
    tmpfs:
      - /tmp:rw,noexec,nosuid,size=128m
    security_opt:
      - no-new-privileges:true           # Chống leo thang đặc quyền
    cap_drop:
      - ALL                              # Tước bỏ toàn bộ Linux capabilities thừa
    network_mode: bridge
```

---

## 7. LỘ TRÌNH THI CÔNG & TIÊU CHUẨN NGHIỆM THU (ROADMAP & ACCEPTANCE)

### 7.1. Lộ Trình Triển Khai Kỹ Thuật (Phased Implementation Roadmap)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      LỘ TRÌNH THI CÔNG AUTONOMOUS LOOP                      │
├───────────────┬───────────────────────────────────┬─────────────────────────┤
│ Giai Đoạn     │ Nội Dung Kỹ Thuật Chi Tiết        │ Sản Phẩm Nghiệm Thu     │
├───────────────┼───────────────────────────────────┼─────────────────────────┤
│ GIAI ĐOẠN P0  │ 1. Mở rộng `subagents.py`: Thêm   │ - File hồ sơ mới cho    │
│ Chuẩn Hóa     │    profile cho `test_generator`,  │   test_generator,       │
│ Nhân Sự &     │    `docker_runner`, `review_triad`│   docker_runner, triad. │
│ Schemas       │ 2. Khởi tạo 4 tệp JSON Schemas    │ - 100% schemas hợp lệ   │
│               │    Draft-07 trong `schemas/`.     │   với jsonschema CLI.   │
├───────────────┼───────────────────────────────────┼─────────────────────────┤
│ GIAI ĐOẠN P1  │ 1. Xây dựng `diagnostic_parser.py`│ - Script parse log lọc  │
│ Engine Thu    │    khử ANSI và trích stack trace. │   ANSI đạt 100% test.   │
│ Giữ Log &     │ 2. Xây dựng `docker_qa_harness.py`│ - Container non-root    │
│ Ngắt Mạch     │    chạy container bắt exit code.  │   trả về JSON chuẩn khi │
│               │ 3. Xây dựng `circuit_breaker.py`. │   cố tình làm fail test.│
├───────────────┼───────────────────────────────────┼─────────────────────────┤
│ GIAI ĐOẠN P2  │ 1. Đóng gói skill                 │ - Skill xuất hiện trong │
│ Đóng Gói      │    `.agents/skills/speckit.auto-  │   `bro-skills list`.    │
│ Skill &       │    loop/` và file `SKILL.md`.     │ - Workflow điều phối    │
│ Workflow      │ 2. Thêm workflow điều phối        │   chạy trơn tru trên    │
│               │    `00-speckit.auto-loop.md`.     │   CLI và Antigravity.   │
├───────────────┼───────────────────────────────────┼─────────────────────────┤
│ GIAI ĐOẠN P3  │ 1. Chạy E2E Benchmark trên 1 tính │ - Tự động sửa lỗi qua   │
│ Kiểm Thử Tự Trị│    năng thực tế có chủ đích gài lỗi│   2 vòng revision.      │
│ E2E Benchmark │ 2. Thử nghiệm ngắt mạch Circuit   │ - Triad chấm đạt >= 85. │
│               │    Breaker khi ép lặp quá 3 lần.  │ - Zero context overflow.│
└───────────────┴───────────────────────────────────┴─────────────────────────┘
```

---

### 7.2. Bảng Đối Chiếu Tiêu Chuẩn Nghiệm Thu Khách Quan (Objective Verification Checklist)

| Tiêu Chí Kiểm Tra | Yêu Cầu Tối Thiểu | Bằng Chứng Đạt Được Trong Blueprint | Trạng Thái |
|---|---|---|:---:|
| **Mô Hình Phân Cấp** | Tối thiểu 4 tầng, 8 vai trò chuyên trách | Tầng 1 (Orch, Arch), Tầng 2 (DB, BE, FE), Tầng 3 (TestGen, DockerQA), Tầng 4 (Triad) | ✅ ĐẠT |
| **Hợp Đồng Dữ Liệu** | Phải có Contract Freeze trước khi thi công | Quy tắc Contract-First, `@architect` ký duyệt `types.ts`, DDL trước khi code | ✅ ĐẠT |
| **Adversarial QA** | Tách riêng Tester khỏi Implementer | Vai trò `@test_generator` Red-Team sinh Unit, Edge, Failure, BVA, Idempotency tests | ✅ ĐẠT |
| **Docker-First & An Toàn**| Non-root container, cổng ENV-first | `user: "10001:10001"`, cổng linh hoạt từ `.env`, cấm chạy root container | ✅ ĐẠT |
| **Tiêu Chuẩn UI/UX** | Chống chói & Zero-Annotation | Cấm `#FFFFFF` nền canvas, Off-White `#F8F9FA`, Deep Charcoal `#1E293B`, saturation $\le 75\%$, cấm chú thích thừa, 1:1 skeleton | ✅ ĐẠT |
| **Đánh Chặn Lỗi** | Tối thiểu 5 cấp độ đánh chặn | Cấp 1 (Syntax/Type), Cấp 2 (Docker Runtime), Cấp 3 (Test), Cấp 4 (Sec), Cấp 5 (Triad) | ✅ ĐẠT |
| **Bộ Ngắt Mạch** | Giới hạn vòng lặp & chống flip-flop | Tối đa 3 lần lặp, AST hash oscillation detector, anti-regression rollback | ✅ ĐẠT |
| **JSON Schemas** | Hợp lệ theo chuẩn JSON Schema Draft-07 | 4 full schemas: TaskDAG, DockerReport, FeedbackTicket, TriadScorecard | ✅ ĐẠT |
| **Sơ Đồ Kiến Trúc** | Mermaid Sequence & State Machine | 2 sơ đồ Mermaid production-grade mô tả chi tiết toàn bộ chu trình và trạng thái | ✅ ĐẠT |
| **Token Protection** | Micro-Context Isolation & Diff Payloads | Giới hạn log 25 dòng anchor, giao tiếp tệp đĩa, diff-only payload cho Triad | ✅ ĐẠT |

---

## 8. KẾT LUẬN (ARCHITECTURAL CONCLUSION)

Bản thiết kế kiến trúc **`ARCH-SPEC-R3-AUTONOMOUS-LOOP`** cung cấp một giải pháp toàn diện, có cấu trúc chặt chẽ và khả thi 100% để biến `bro-skills` thành một hệ thống studio phát triển phần mềm tự trị đẳng cấp cao.

Bằng cách kết hợp:
1. **Sự chuyên môn hóa sâu của 8 vai trò AI**.
2. **Quy trình kiểm thử đối kháng (Adversarial Testing) trong container Docker cô lập**.
3. **Vòng lặp tự lành dựa trên vé phản hồi có cấu trúc (Structured Diagnostics)**.
4. **Sự bảo vệ nghiêm ngặt của Bộ ngắt mạch (Circuit Breaker) và Cơ chế tiết kiệm Token**.
5. **Tiêu chuẩn chất lượng khắt khe của Hội đồng Thẩm định Review Triad**.

Hệ thống đảm bảo mọi dòng mã được sinh ra đều là sản phẩm của một quy trình công nghệ bài bản, an toàn, có khả năng tự sửa lỗi và đạt chất lượng tiệm cận với các tiêu chuẩn kỹ thuật phần mềm cao nhất.
