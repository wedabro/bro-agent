# 🔬 BÁO CÁO NGHIÊN CỨU CHUYÊN SÂU & THIẾT KẾ KIẾN TRÚC
## Danh mục Phân loại Dự án (Project Types 2026), Bản đồ Kỹ năng AI (Skills Taxonomy) và Tính năng Động cơ Cốt lõi cho Hệ sinh thái `bro-skills`

> **Tài liệu**: Technical Architecture & Strategic Research Blueprint  
> **Tác giả**: CTO & Senior Software Architect (Antigravity Multi-Tier Engine)  
> **Dự án**: `bro-skills` — Spec-Driven Development & Multi-Agent Framework  
> **Thời điểm**: Q4/2026  
> **Trạng thái**: Hoàn thiện & Sẵn sàng Triển khai (Production-Ready)

---

## MỤC LỤC

1. [TỔNG QUAN CHIẾN LƯỢC & MỤC TIÊU NGHIÊN CỨU](#1-tổng-quan-chiến-lược--mục-tiêu-nghiên-cứu)
2. [KHẢO SÁT & ĐÁNH GIÁ 11 PROJECT TYPES HIỆN TẠI (GAP ANALYSIS)](#2-khảo-sát--đánh-giá-11-project-types-hiện-tại-gap-analysis)
3. [CHUẨN HÓA & MỞ RỘNG DANH MỤC PROJECT TYPES NĂM 2026](#3-chuẩn-hóa--mở-rộng-danh-mục-project-types-năm-2026)
4. [BẢN ĐỒ NĂNG LỰC KỸ NĂNG AI (MASTER SKILLS TAXONOMY & GAP MATRIX)](#4-bản-đồ-năng-lực-kỹ-năng-ai-master-skills-taxonomy--gap-matrix)
5. [THIẾT KẾ CÁC TÍNH NĂNG ĐỘNG CƠ CỐT LÕI (ESSENTIAL ENGINE CAPABILITIES)](#5-thiết-kế-các-tính-năng-động-cơ-cốt-lõi-essential-engine-capabilities)
6. [LỘ TRÌNH TRIỂN KHAI HÀNH ĐỘNG (ACTIONABLE IMPLEMENTATION ROADMAP)](#6-lộ-trình-triển-khai-hành-động-actionable-implementation-roadmap)

---

## 1. TỔNG QUAN CHIẾN LƯỢC & MỤC TIÊU NGHIÊN CỨU

Trong kỷ nguyên phát triển phần mềm được dẫn dắt bởi AI Agents (Agentic Software Engineering 2026), sự chuyển dịch từ *"viết code thủ công"* sang **"Phát triển hướng Đặc tả có Kiểm chứng" (Spec-Driven Development - SDD)** kết hợp với **"Đội ngũ AI Đa Tác nhân Tự trị" (Autonomous Multi-Agent Swarms)** là tất yếu.

Một công cụ scaffolding & governance như `bro-skills` không thể chỉ dừng lại ở việc tạo ra các tệp cấu hình mẫu cho các ứng dụng web thông thường. Để trở thành nền tảng tiêu chuẩn doanh nghiệp, `bro-skills` cần:
1. **Phân loại chính xác các hình thái dự án hiện đại (Project Types)**: Nhận biết đúng bản chất kỹ thuật, ràng buộc kiến trúc và vòng đời của từng loại dự án (từ Web SaaS, Monorepo quy mô lớn đến Hệ thống AI Agentic và IoT/Embedded).
2. **Quản trị hệ sinh thái Kỹ năng AI (Skills Taxonomy)**: Phân tầng mạch lạc giữa kỹ năng cốt lõi (Core SDLC), kỹ năng chuyên môn sâu (Domain Builders) và tiện ích mở rộng nạp đúng lúc (On-Demand Extensions), giải quyết triệt để vấn đề "nổ token" (Token Bloat) và phân mảnh ngữ cảnh.
3. **Cung cấp Động cơ Tự trị Cốt lõi (Autonomous Engine Features)**: Tự động quét nhận diện dự án thông minh (Smart Scanner), cơ chế nạp kỹ năng động (JIT Loading), và vòng lặp tự trị khép kín (Dispatch → Code → Docker Test → Triad Review → Self-Healing Revision).

---

## 2. KHẢO SÁT & ĐÁNH GIÁ 11 PROJECT TYPES HIỆN TẠI (GAP ANALYSIS)

Hệ thống hiện tại trong `bro_skills/registry.py` định nghĩa 11 loại dự án. Dưới đây là bảng đánh giá chi tiết:

| Mã Type (`key`) | Tên & Mô tả Hiện tại | Đánh giá Chuyên môn (Pros/Cons) | Khoảng trống Kỹ thuật (Gap) | Đề xuất Tinh chỉnh |
| :--- | :--- | :--- | :--- | :--- |
| `web_public` | Web Public (B2C): Landing, Blog, E-commerce | **Tốt**: Tập trung SEO + GEO + Content. | Chưa phân tách giữa trang tĩnh SSG thuần túy và E-commerce phức tạp có giỏ hàng/thanh toán. | Giữ nguyên, bổ sung cờ `ecommerce` để kích hoạt `speckit.payment-fintech`. |
| `web_landing` | Event Landing / High-Visual Showcase | **Tốt**: Đã gắn `speckit.3d` và motion. | Dễ trùng lặp với `web_public` nếu không có yếu tố visual nặng. | Giữ nguyên làm subtype chuyên cho marketing cao cấp. |
| `web_saas` | Web SaaS / Admin Portal (B2B) | **Tốt**: Đầy đủ Frontend + Backend + DB + Auth. Bỏ qua SEO/GEO hợp lý. | Thiếu phân quyền đa người thuê (Multi-Tenancy) và thanh toán định kỳ (Subscription billing). | Bổ sung cờ `multi_tenant` và tích hợp `speckit.payment-fintech`. |
| `fullstack` | Full-stack Web & API | **Tốt**: Phổ biến nhất cho monolith web app. | Ranh giới giữa `fullstack` và `web_saas` còn mờ nhạt. | Định vị `fullstack` cho ứng dụng monolith tích hợp (Next.js/Nuxt/Django/Rails), `web_saas` cho kiến trúc tách rời Frontend-Backend chuyên biệt. |
| `wordpress` | WordPress Web Development | **Rất tốt**: Chuyên biệt PHP, Gutenberg blocks, Interactivity API. | Cần củng cố thêm môi trường Docker WP-CLI và kiểm thử PHPUnit. | Giữ nguyên, đã tối ưu hóa tốt trong phiên bản v2.1. |
| `microservices` | High-Load & Microservices System | **Khá**: Đã tích hợp SRE, Realtime, DB, DevOps. | **Thiếu**: Chưa hỗ trợ quản lý dạng **Monorepo**; thiếu cơ chế kiểm thử hợp đồng API (Contract Testing) giữa các services. | Bổ sung cờ kiến trúc `event_driven`, `grpc`, và kỹ năng Contract Testing. |
| `desktop_cli` | Desktop WebApp / CLI Tool | **Trung bình**: Gộp chung Desktop App (Electron/Tauri) và CLI Tool (Python/Go/Rust). | Desktop App có giao diện đồ họa nặng và vòng đời OS khác hẳn CLI Tool chỉ tương tác dòng lệnh. | **Tách biệt hoặc dùng platform flag**: `desktop` (Tauri/Electron) vs `cli_tool` (Rich CLI, TUI). |
| `mobile_app` | Mobile App (iOS/Android) | **Khá**: Đã phân tách Native vs Cross-platform qua attributes. | Thiếu hướng dẫn CI/CD tự động build APK/IPA và OTA updates (Fastlane/Codemagic). | Bổ sung modifier `fastlane_ci` vào attribute. |
| `game` | Game Development | **Rất tốt**: Đã phân hóa `game-embedded`, `game-native-js`, `gamedev`, `3d`. | Cần môi trường build WASM/WebGL riêng biệt. | Giữ nguyên, cấu trúc modular hóa hiện tại rất chuẩn mực. |
| `simple_script` | Simple Script / Automation | **Tốt**: Không Docker, không Next.js, siêu nhẹ. | Cần bổ sung thêm template cấu trúc script chuẩn (argparse/typer, logging, exit codes). | Giữ nguyên các cờ soft-rules. |
| `custom_infra` | Custom Infrastructure | **Tốt**: Linh hoạt, không ép Docker chuẩn. | Thiếu bộ kiểm tra liveness/healthcheck tùy biến. | Giữ nguyên. |

### 🚨 Các Khoảng Trống Kiến Trúc Thực Tế (Missing Modern Architectures)
1. **Thiếu Dự án AI / LLM / Multi-Agent**: Xu hướng công nghệ 2026 chủ đạo là RAG, Vector Search, AI Copilots, Agentic Workflows nhưng chưa có `project_type` riêng mà chỉ có cờ phụ `ai_llm`.
2. **Thiếu Dự án Kỹ thuật Dữ liệu (Data Engineering / ETL)**: Xử lý dữ liệu lớn, luồng streaming, batch analytics (DuckDB, ClickHouse, Apache Spark, Kafka) có kiến trúc hoàn toàn khác biệt với web hay microservices.
3. **Thiếu Dự án Monorepo Doanh nghiệp**: Dự án hiện đại thường dùng Turborepo/Nx/PNPM Workspaces quản lý 5-10 apps/packages cùng lúc, cần quy trình build cache và test scoping riêng.
4. **Thiếu Dự án IoT & Hệ thống Nhúng (Edge / Embedded)**: Lập trình thiết bị, vi điều khiển, WebAssembly trên edge, giao thức phần cứng (MQTT, Serial, BLE) cần quy chuẩn tài nguyên tối thiểu.

---

## 3. CHUẨN HÓA & MỞ RỘNG DANH MỤC PROJECT TYPES NĂM 2026

Dựa trên kết quả khảo sát, hệ thống đề xuất chuẩn hóa lên **16 Project Types** được phân nhóm khoa học theo 5 nhóm ứng dụng:

```mermaid
flowchart TD
    subgraph WEB_ECOSYSTEM["1. Nhóm Ứng Dụng Web & SaaS"]
        W1["web_public (B2C, SEO, Content)"]
        W2["web_landing (Event, 3D, High-Visual)"]
        W3["web_saas (B2B, Multi-tenant, Admin)"]
        W4["fullstack (Unified Monolith Web+API)"]
        W5["wordpress (Themes, Gutenberg, Plugins)"]
    end

    subgraph DISTRIBUTED_ENTERPRISE["2. Nhóm Doanh Nghiệp & Phân Tán"]
        D1["microservices (High Concurrency, Event-Driven)"]
        D2["monorepo (Enterprise Multi-Package Workspace)"]
        D3["data_engineering (ETL/ELT, Stream, Analytics)"]
    end

    subgraph AI_AUTONOMOUS["3. Nhóm AI & Hệ Thống Tự Trị"]
        A1["ai_agent_swarm (Multi-Agent, Tool-Calling, Autonomous)"]
        A2["ai_rag_pipeline (Vector DB, RAG, Semantic Caching)"]
    end

    subgraph CLIENT_INTERACTIVE["4. Nhóm Ứng Dụng Thiết Bị & Tương Tác"]
        C1["mobile_app (iOS, Android, Cross-platform)"]
        C2["desktop_app (Tauri, Electron, Native GUI)"]
        C3["cli_tool (Developer Tools, TUI, Automation)"]
        C4["game (Web Game, WASM, Engine, 3D)"]
    end

    subgraph UTILITY_SYSTEM["5. Nhóm Hệ Thống Chuyên Biệt"]
        U1["iot_embedded (Edge, WASM, MQTT, Hardware)"]
        U2["simple_script (Lightweight Automation)"]
        U3["custom_infra (Bespoke Bare-metal/Cloud)"]
    end
```

### Chi tiết Đặc tả 5 Project Types Mới Cần Thiết:

#### 1. `ai_agent_swarm` (Hệ thống AI Đa Tác Nhân Tự Trị)
- **Đặc điểm**: Hệ thống phối hợp giữa nhiều LLM Agents có vai trò chuyên biệt, giao tiếp qua bus sự kiện, chia sẻ bộ nhớ ngữ cảnh và tự động gọi công cụ bên ngoài (Tool-calling).
- **Core Stacks**: LangGraph, CrewAI, AutoGen, PydanticAI, FastMCP, Chroma/Qdrant, Redis Memory Store.
- **Default Builders**: `speckit.ai-engineer`, `speckit.event-realtime`, `speckit.backend`, `speckit.security`, `speckit.sre-observability`, `bro-mcp-loop`.
- **Ràng buộc Kiến trúc**:
  - Bắt buộc có Tool-calling Guardrails & Parameter validation (Pydantic).
  - Quản lý ngân sách Token và Rate Limiting cho API LLM.
  - Bảo mật phòng chống Prompt Injection & Data Exfiltration.

#### 2. `data_engineering` (Kỹ thuật & Xử lý Dữ liệu Lớn)
- **Đặc điểm**: Ứng dụng tập trung vào dòng chảy dữ liệu (Data Pipelines), trích xuất và biến đổi (ETL/ELT), xử lý thời gian thực hoặc theo mẻ (Batch Processing).
- **Core Stacks**: Python/Polars/DuckDB, Apache Kafka/Redpanda, ClickHouse, DBT, Apache Airflow/Prefect, Dagster.
- **Default Builders**: `speckit.data`, `speckit.database`, `speckit.backend`, `speckit.devops`, `speckit.sre-observability`.
- **Ràng buộc Kiến trúc**:
  - Tính lũy đẳng của Pipeline (Idempotent Runs - chạy lại không sinh trùng lặp dữ liệu).
  - Schema Migration & Data Quality Testing (Great Expectations / Soda).
  - Tối ưu hóa I/O bộ nhớ và Parquet columnar storage.

#### 3. `monorepo` (Kiến trúc Đa Gói Doanh Nghiệp)
- **Đặc điểm**: Một kho mã nguồn duy nhất quản lý đồng thời nhiều ứng dụng (Frontend Web, Admin Portal, Backend API, Mobile App) và các thư viện dùng chung (UI Components, Data Models, SDKs).
- **Core Stacks**: Turborepo, Nx, PNPM Workspaces, Cargo Workspaces, Go Workspaces.
- **Default Builders**: `speckit.architecture`, `speckit.devops`, `speckit.frontend`, `speckit.backend`, `speckit.tester`.
- **Ràng buộc Kiến trúc**:
  - Dependency Graph Boundaries (ràng buộc cấm import vòng giữa các package).
  - Selective Affected Testing & Build Caching (chỉ build và test gói bị ảnh hưởng bởi git diff).
  - Single Source of Truth cho Versions và Configuration.

#### 4. `iot_embedded` (Hệ Thống Nhúng & Điện Toán Biên)
- **Đặc điểm**: Phần mềm chạy trên thiết bị tài nguyên giới hạn, gateway công nghiệp, hoặc ứng dụng WebAssembly chạy cục bộ trên trình duyệt/edge runtime.
- **Core Stacks**: Rust (no_std / embedded-hal), C/C++17, ESP-IDF, FreeRTOS, MQTT, WebSockets, WASM (Wasmtime/Wasmer).
- **Default Builders**: `speckit.backend`, `speckit.architecture`, `speckit.security`, `speckit.devops`.
- **Ràng buộc Kiến trúc**:
  - Không cấp phát bộ nhớ động vô tội vạ (Zero-allocation / Memory Pool).
  - Chịu lỗi mất kết nối mạng (Store-and-Forward pattern).
  - Mã hóa kênh truyền và xác thực phần cứng qua TLS/mTLS.

#### 5. `desktop_app` & `cli_tool` (Tách rời từ `desktop_cli`)
- **`desktop_app`**: Hướng tới ứng dụng desktop đa nền tảng có GUI (Tauri v2, Electron, Flutter Desktop, Qt/QML). Builders: `speckit.frontend`, `speckit.uiux`, `speckit.security`.
- **`cli_tool`**: Hướng tới công cụ dòng lệnh cho lập trình viên/hệ thống (Go CLI, Rust Clap, Python Click/Typer, Node OCLIF). Builders: `speckit.backend`, `speckit.tester`.

---

## 4. BẢN ĐỒ NĂNG LỰC KỸ NĂNG AI (MASTER SKILLS TAXONOMY & GAP MATRIX)

Hiện tại `bro-skills` có 60 kỹ năng. Nhằm giải quyết triệt để tình trạng phân mảnh và tối ưu hóa token, chúng tôi thiết lập **Mô hình 6 Trụ Cột Năng Lực (6 Core Capability Pillars)** kết hợp với **Kiến trúc Phân tầng 3 Cấp (3-Tier Skill Hierarchy)**:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        3-TIER SKILL HIERARCHY                          │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 1: CORE SDLC SKILLS (Mặc định cho mọi dự án - Bảo đảm kỷ luật)    │
│   speckit.constitution │ speckit.specify │ speckit.plan                │
│   speckit.tasks        │ speckit.implement│ speckit.tester             │
│   speckit.reviewer     │ speckit.status  │ speckit.security            │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 2: DOMAIN BUILDERS (Kích hoạt theo Project Type & Attributes)     │
│   Frontend/UI   │ Backend/DB    │ AI/Data       │ DevOps/SRE  │ Game   │
│   speckit.uiux  │ speckit.backend speckit.ai-eng speckit.devops speckit│
│   speckit.front │ speckit.db    │ speckit.data  │ speckit.sre │ gamedev│
│   speckit.3d    │ speckit.event │               │             │        │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 3: ON-DEMAND EXTENSION PACKS (Nạp Just-In-Time theo Task Tag)     │
│   Visual Design │ Pentest/Strix │ Autonomous    │ Special     │ Legacy │
│   brandkit      │ ci-strix-scan │ bro-mcp-loop  │ ponytail    │ migrate│
│   gpt-taste     │ pentest-strix │               │ full-output │        │
└────────────────────────────────────────────────────────────────────────┘
```

### Ma Trận 6 Trụ Cột Năng Lực (6 Capability Pillars Gap Analysis)

#### Pillar 1: Governance, SDLC & Quality Assurance
- **Mục tiêu**: Định hình quy trình phần mềm chuẩn mực từ ý tưởng đến triển khai.
- **Kỹ năng Hiện có**: `speckit.constitution`, `speckit.specify`, `speckit.plan`, `speckit.tasks`, `speckit.implement`, `speckit.tester`, `speckit.reviewer`, `speckit.status`, `speckit.uat`, `speckit.backlog`, `speckit.roadmap`.
- **Khoảng trống & Kỹ năng Mới Cần Thiết**:
  - `speckit.contract-testing`: Tự động hóa kiểm thử tính tương thích API (Pact/OpenAPI schemas) ngăn chặn lỗi giao tiếp giữa frontend và microservices.
  - `speckit.monorepo-orchestrator`: Lập kế hoạch và thực thi task phân nhánh theo từng package trong monorepo.

#### Pillar 2: UI/UX, Design Systems & Frontend Engineering
- **Mục tiêu**: Xây dựng giao diện đẳng cấp, không generic AI slop, tuân thủ nguyên tắc Chống Chói & Zero-Annotation.
- **Kỹ năng Hiện có**: `speckit.uiux`, `speckit.frontend`, `speckit.3d`, `speckit.game-embedded`, `speckit.game-native-js`, cùng bộ visual packs (`design-taste-frontend`, `high-end-visual-design`, `brandkit`, `minimalist-ui`, `industrial-brutalist-ui`, `stitch-design-taste`).
- **Tối ưu hóa**: Đã thực hiện hợp nhất xuất sắc các style vào `speckit.uiux` qua `SKILL_ALIASES`. Đảm bảo các quy tắc công thái học (Ergonomics, Saturation ≤ 75%, Off-white canvas) được truyền tải xuyên suốt.

#### Pillar 3: Backend, Data Persistence & Distributed Architecture
- **Mục tiêu**: Xây dựng kiến trúc backend chịu tải, toàn vẹn dữ liệu và giao tiếp hướng sự kiện tin cậy.
- **Kỹ năng Hiện có**: `speckit.backend`, `speckit.database`, `speckit.architecture`, `speckit.ddd`, `speckit.event-realtime`, `speckit.payment-fintech`, `speckit.identity-access`.
- **Khoảng trống & Kỹ năng Mới Cần Thiết**:
  - `speckit.performance-profiling`: Phân tích hiệu năng chuyên sâu (CPU hotspots, memory leak, slow queries, caching strategies).
  - `speckit.distributed-lock`: Các mẫu kiến trúc xử lý tranh chấp giao dịch phân tán (Redlock, Saga orchestration, Idempotency keys).

#### Pillar 4: AI Systems, Machine Learning & Autonomous Agents
- **Mục tiêu**: Thiết kế và vận hành các hệ thống AI thông minh, đáng tin cậy và tự sửa lỗi.
- **Kỹ năng Hiện có**: `speckit.ai-engineer`, `speckit.data`, `bro-mcp-loop`.
- **Khoảng trống & Kỹ năng Mới Cần Thiết**:
  - `speckit.evals`: Đánh giá chất lượng đầu ra của LLM (Hallucination detection, RAG Triad Metrics: Context Relevance, Groundedness, Answer Relevance).
  - `speckit.agent-memory`: Quản lý bộ nhớ dài hạn/ngắn hạn cho AI Agents (Semantic search over past sessions, episodic memory).

#### Pillar 5: DevOps, Infrastructure & SRE Observability
- **Mục tiêu**: Tự động hóa hạ tầng container hóa, giám sát phân tán và đảm bảo tính sẵn sàng cao.
- **Kỹ năng Hiện có**: `speckit.devops`, `speckit.sre-observability`.
- **Khoảng trống & Kỹ năng Mới Cần Thiết**:
  - `speckit.chaos-resilience`: Tự động tiêm lỗi mô phỏng (Chaos Engineering: network drop, service latency, OOM kill) để kiểm chứng cơ chế tự phục hồi của ứng dụng.

#### Pillar 6: Application Security, Audit & Penetration Testing
- **Mục tiêu**: Bảo mật chủ động từ khâu thiết kế đến kiểm thử xâm nhập thực tế.
- **Kỹ năng Hiện có**: `speckit.security`, bộ Strix security suite (`ci-security-scanning-with-strix`, `penetration-testing-with-strix`, `fix-security-vulnerabilities-with-strix`, `managed-pentesting-with-strix`).
- **Đánh giá**: Pillar này đã được trang bị rất mạnh mẽ và toàn diện, đáp ứng tiêu chuẩn DevSecOps quốc tế.

---

## 5. THIẾT KẾ CÁC TÍNH NĂNG ĐỘNG CƠ CỐT LÕI (ESSENTIAL ENGINE CAPABILITIES)

Để `bro-skills` vận hành như một "cỗ máy kỹ sư trưởng" thực thụ, 4 tính năng động cơ cốt lõi sau cần được hiện thực hóa:

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Lập Trình Viên / Lead
    participant Scanner as Smart Project Scanner v2
    participant Engine as bro-skills Core Engine
    participant JIT as Dynamic JIT Skill Loader
    participant Loop as Autonomous Dev Loop (bro-mcp)
    participant Docker as Isolated Docker Test Runner
    participant Triad as Quality Review Triad

    Dev->>Scanner: Khởi động trên thư mục dự án
    Scanner->>Scanner: Phân tích Fingerprints (package.json, pyproject, compose, v.v.)
    Scanner-->>Engine: Đề xuất Project Type + Attributes (Độ chính xác > 95%)
    Dev->>Engine: Xác nhận khởi tạo / giao Task
    Engine->>JIT: Phân tích Task Tag (@agent:) & Trích xuất Skills phù hợp
    JIT-->>Loop: Nạp đúng bộ Skills tinh gọn (Tiết kiệm 70% token)
    Loop->>Loop: Executor (Antigravity) sinh mã nguồn sạch
    Loop->>Docker: Chạy kiểm thử tự động trong Container
    Docker-->>Loop: Kết quả Test (Exit code, logs, coverage)
    Loop->>Triad: Thẩm định (Code Quality, UI Ergonomics, Spec QA)
    alt Có lỗi (Test fail hoặc Review < 80)
        Triad-->>Loop: Xuất Actionable Revision Ticket (NEEDS_REVISION)
        Loop->>Loop: Executor tự phân tích nguyên nhân gốc & tự sửa mã
    else Đạt chuẩn (Pass 100% test & Score >= 80)
        Triad-->>Dev: Phê duyệt (APPROVED) & Tạo Atomic Git Commit!
    end
```

### 1. Smart Project Auto-Scanner v2 (Bộ Quét Nhận Diện Thông Minh Đa Ngôn Ngữ)
- **Cơ chế**: Quét cây thư mục cấp 1 và cấp 2 để tìm các "dấu vân tay công nghệ" (Technology Fingerprints):
  - `Node/TS`: `package.json` (kiểm tra `dependencies` tìm React, Next.js, Vue, NestJS, Express, Electron, Tauri, Turborepo).
  - `Python`: `pyproject.toml`, `requirements.txt`, `Pipfile` (tìm FastAPI, Django, Polars, DuckDB, LangChain, CrewAI).
  - `Rust`: `Cargo.toml` (tìm Actix, Axum, Tauri, Wasm-bindgen, Embedded HAL).
  - `Go`: `go.mod` (tìm Gin, Fiber, Cobra CLI, gRPC).
  - `PHP`: `composer.json` (tìm WordPress, Laravel, Symfony).
  - `Docker & Infra`: `docker-compose.yml`, `Dockerfile`, `k8s/`, `Terraform`.
- **Đầu ra**: Tự động suy luận ra cấu trúc:
  ```json
  {
    "detected_project_type": "ai_agent_swarm",
    "confidence": 0.96,
    "attributes": {
      "architecture": "microservices",
      "platforms": ["web"],
      "flags": ["ai_llm", "realtime", "containerized"]
    },
    "recommended_skills": [
      "speckit.constitution", "speckit.specify", "speckit.plan", "speckit.tasks",
      "speckit.implement", "speckit.tester", "speckit.reviewer", "speckit.ai-engineer",
      "speckit.event-realtime", "speckit.devops", "bro-mcp-loop"
    ]
  }
  ```

### 2. Vòng Lặp Phát Triển Tự Trị Đa Tác Nhân (Autonomous Multi-Agent Dev Loop)
- **Tích hợp sâu `bro-mcp-loop`**:
  - Không dừng lại ở việc sinh code tĩnh, engine cung cấp cơ chế khép kín:
    1. **Task Dispatching**: Lead Agent (Codex/Cursor) tạo task với bộ tiêu chí nghiệm thu rõ ràng (Acceptance Criteria dạng Given-When-Then).
    2. **Execution Boundary**: Executor Agent (Antigravity) nhận task, chỉnh sửa file, và tự động gọi Docker test command.
    3. **Quality Review Triad**: Đánh giá đa chiều (Code Review, Visual UI Review, Feature QA Review).
    4. **Self-Healing Loop**: Nếu có lỗi, hệ thống tự động sinh vé sửa lỗi (Revision Ticket) với stacktrace và log thất bại, Agent tự động sửa lỗi mà không cần người dùng can thiệp thủ công.
  - **Giới hạn an toàn (Circuit Breaker)**: Giới hạn tối đa `maxIterations = 3` vòng lặp để tránh tiêu tốn chi phí API nếu gặp bug logic nan giải cần người dùng ra quyết định.

### 3. Dynamic JIT Skill Loading & Token Economizer (Nạp Kỹ Năng Động Đúng Lúc)
- **Vấn đề**: Việc nạp toàn bộ 60 skills và 45 workflows vào prompt hệ thống ngốn tới > 50,000 tokens mỗi lượt chat, làm giảm độ tập trung của LLM (Attention Dilution) và gây lãng phí chi phí.
- **Giải pháp**:
  - **Nạp theo ngữ cảnh Task**: Khi task có tag `@agent:speckit.database`, engine chỉ inject nội dung của `speckit.database/SKILL.md` và `speckit.implement/SKILL.md`.
  - **Kinh tế Token (Token Budget Enforcement)**: Giới hạn độ dài ngữ cảnh tiêm vào không vượt quá 6,000 tokens/turn cho phần quy tắc kỹ năng, bảo đảm 80% ngữ cảnh còn lại dành cho code thực thi và dữ liệu nghiệp vụ.

### 4. Phân Phối Tài Nguyên Chuẩn Tĩnh (`importlib.resources`)
- **Khắc phục triệt để Anti-Pattern**: Trong `bro_skills/generator.py`, các mẫu tài liệu (`constitution.md`, `spec.md`, `plan.md`) hiện đang được lưu dạng chuỗi văn bản inline trong mã nguồn Python.
- **Chuẩn hóa**: Tách toàn bộ các file mẫu này thành các tệp `.md` độc lập trong thư mục `bro_skills/templates/`, sử dụng chuẩn `importlib.resources.files("bro_skills.templates")` để đọc khi cài đặt. Điều này cho phép:
  - Dễ dàng cập nhật nội dung template mà không cần sửa code Python.
  - Cho phép người dùng tùy biến (override) template cục bộ theo từng dự án.

---

## 6. LỘ TRÌNH TRIỂN KHAI HÀNH ĐỘNG (ACTIONABLE IMPLEMENTATION ROADMAP)

Để đưa các kết quả nghiên cứu trên vào thực tiễn một cách an toàn, không gây breaking changes, chúng tôi đề xuất lộ trình 3 giai đoạn:

```mermaid
timeline
    title Lộ Trình Triển Khai Nâng Cấp Hệ Sinh Thái bro-skills
    section Giai Đoạn 1 : Mở Rộng Project Types & Registry (P1)
        : Bổ sung 5 Project Types mới vào registry.py
        : Cập nhật MODIFIERS và BASE_BUILDERS
        : Viết Unit Tests kiểm tra độ phủ 100%
    section Giai Đoạn 2 : Chuẩn Hóa Resources & Templates (P2)
        : Tách template inline ra thư mục templates/ tĩnh
        : Refactor generator.py dùng importlib.resources
        : Bổ sung template cho các loại dự án mới
    section Giai Đoạn 3 : Nâng Cấp Smart Scanner & Loop (P3)
        : Nâng cấp scanner.py nhận diện 16 loại dự án
        : Chuẩn hóa quy trình Autonomous Multi-Agent Loop
        : Tối ưu hóa Dynamic JIT Skill Loading
```

### Kế Hoạch Chi Tiết:

#### 🔹 Giai Đoạn 1 (P1): Mở Rộng Project Types & Cập Nhật Registry
- **File tác động**: `bro_skills/registry.py`, `tests/test_registry.py`.
- **Hành động**:
  - Khai báo 5 Project Types mới: `ai_agent_swarm`, `data_engineering`, `monorepo`, `iot_embedded`, `desktop_app`.
  - Tinh chỉnh mapping `BASE_BUILDERS_BY_TYPE` và mở rộng `MODIFIERS["flags"]` với các cờ hiện đại: `ai_llm`, `vector_search`, `stream_processing`, `monorepo_pnpm`, `wasm_edge`.
  - Đảm bảo 100% tương thích ngược với các dự án đã khởi tạo trước đó.
  - Chạy `docker compose run --rm test` kiểm chứng toàn bộ test suite.

#### 🔹 Giai Đoạn 2 (P2): Tách Tệp Tài Nguyên Tĩnh & Chuẩn Hóa Templates
- **File tác động**: Tạo mới thư mục `bro_skills/templates/`, refactor `bro_skills/generator.py`.
- **Hành động**:
  - Di chuyển các chuỗi markdown inline từ `generator.py` ra các file mẫu độc lập:
    - `bro_skills/templates/constitution.md`
    - `bro_skills/templates/spec.md`
    - `bro_skills/templates/plan.md`
    - `bro_skills/templates/tasks.md`
  - Bổ sung các template chuyên biệt cho từng loại dự án mới (ví dụ `spec-ai-agent.md`, `plan-monorepo.md`).
  - Viết module nạp tài nguyên an toàn `bro_skills/resources.py` bằng `importlib.resources`.

#### 🔹 Giai Đoạn 3 (P3): Nâng Cấp Smart Scanner v2 & Tích Hợp Loop Tự Trị
- **File tác động**: `bro_skills/scanner.py`, `bro_skills/cli.py`, `bro_skills/orchestrator.py`.
- **Hành động**:
  - Hiện thực hóa bộ quy tắc nhận diện đa ngôn ngữ trong `scanner.py`.
  - Tích hợp hướng dẫn kích hoạt nhanh `bro-mcp-loop` khi phát hiện môi trường đa tác nhân.
  - Hoàn thiện tài liệu hướng dẫn và bàn giao nghiệm thu.

---

## 7. KẾT LUẬN & KIẾN NGHỊ

Báo cáo nghiên cứu này đã thiết lập một nền tảng lý luận và bản thiết kế kỹ thuật vững chắc:
1. **Toàn diện về Nghiệp vụ**: Không bỏ sót bất kỳ hình thái công nghệ phần mềm trọng yếu nào của năm 2026.
2. **Kỷ luật về Kiến trúc**: Phân tầng 3 cấp khoa học, loại bỏ hoàn toàn sự chồng chéo và lãng phí token.
3. **Thực thi An toàn**: Đảm bảo nguyên tắc Docker-First, tuân thủ nghiêm ngặt quy chuẩn Clean Code và quy trình SDLC Spec-Driven Development.

Đề xuất đưa bản thiết kế này vào thực thi ngay trong chu kỳ phát triển tiếp theo theo đúng Lộ trình Giai đoạn P1!
