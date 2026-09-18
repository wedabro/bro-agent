# 📜 Project Constitution

## §0 bro-skills Protocol (REQUIRED)
- **REQUIRED**: All development (Code), testing (Test), and deployment (Deploy Production) activities MUST use `bro-skills`.
- **MANDATORY AUTOMATIC TRIGGER (`/00-speckit.all`)**: Khi người dùng yêu cầu phát triển bất kỳ tính năng hoặc yêu cầu mới nào, Tác nhân AI (Antigravity hoặc bất kỳ Model AI nào) BẮT BUỘC TỰ ĐỘNG kích hoạt workflow `/.agents/workflows/00-speckit.all.md` (`/00-speckit.all`) NGAY LẬP TỨC ở lượt trả lời đầu tiên mà KHÔNG ĐƯỢC ĐỢI NGƯỜI DÙNG NHẮC NHỞ để hoàn thành các bước SDLC (Brainstorm → Specify → Clarify → Plan → Tasks → Analyze) trước khi viết bất kỳ dòng code thực thi nào.
- **Pipeline**: Strictly adhere to the SDLC pipeline: Brainstorm & Align → Specify → Plan → Tasks → Implement.
- **Brainstorming-First**: Before writing any code/spec/plan, the Agent MUST brainstorm with the User to clarify requirements, propose solutions (with pros/cons), and recommend the best path.
- **Tools**: Only use workflows under `.agents/workflows` to execute tasks.

## §1 Infrastructure (DOCKER-FIRST)
- **Docker-First Policy**: Use Docker by default for both Local and Production. DO NOT run `npm`/`node`/`python` directly on host.
- **Local**: Use `docker-compose.yml` for development.
- **Production**: Use `docker-compose.prod.yml` with Security Hardening.
- **Ports**: Flexibly configure ports via environment variables (.env) to avoid conflicts.

## §2 Security & Production Safety
- **FORBIDDEN**: Running `docker compose down -v` on Production.
- **FORBIDDEN**: Manual deployment (MUST use workflows `/deploy-production` or `/deploy-staging`).
- **FORBIDDEN**: Automatic version bumping or pushing version tags (`vX.Y.Z`) without explicit user instruction. Version bump & release tags MUST ONLY be performed when explicitly requested by the User.
- **Confirmation**: Require user confirmation before Deep Clean, Deploy Prod, or Delete Data.
- **Runtime**: Production containers MUST NOT run as root.

## §3 Code Standards & ENV
- **FORBIDDEN hardcoding**: Secrets, tokens, credentials, environment-specific
  URLs, and environment-specific endpoints. Product copy belongs in source or
  i18n resources; runtime configuration belongs in ENV.
- **Sensitive variables**: MUST use ENV (`.env` local, server ENV prod).
  - Prefix: `NEXT_PUBLIC_*`, `API_*`, `DB_*`.
- **Validate**: 
  - Critical variables: `throw new Error()` if missing.
  - Optional variables: `console.error()` if missing.
- **Documentation**: Must have a complete `.env.example` file.

## §4 Workflow & Scripting
- **Automation**: Create scripts when encountering errors or repetitive tasks.
- **Git**: Save scripts in `.agents/scripts` and commit them to version control.
- **Verified Commits**: Commit completed, verified atomic tasks using
  Conventional Commits. Push only when the user explicitly requests publishing
  or the active workflow includes an approved remote-publish boundary.
- **Update**: Update corresponding workflows after creating new scripts.

## §5 UI/UX & Anti-Slop (PREMIUM DESIGN)
- **REQUIRED**: Use the `design-taste-frontend` skill or `/util-speckit.uiux` for UI design.
- **FORBIDDEN**: Using standard template-like UI patterns, default browser colors, or overused AI gradients/shadows.
- **Design System**: MUST comply with Anti-Slop principles (Asymmetric layout, bento grids, Typography-first, Micro-interactions).
- **Zero-Annotation & Self-Explanatory UI**: TUYỆT ĐỐI KHÔNG thêm các khối chú thích, thanh chú giải (legend), ghi chú màu sắc, dòng diễn giải dài dòng hay hint text thừa thãi dưới các card, biểu đồ, bảng hay sơ đồ. Giao diện phải tự giải thích qua icon, nhãn nút bấm rõ ràng và luồng thao tác tự nhiên. Dành toàn bộ diện tích cho dữ liệu nghiệp vụ chính và hành động trực tiếp.


## §6 Multi-Tier AI Architecture (ORGANIZATIONAL PROTOCOL)
- **Tier 1 (Highest) — Tech Lead / System Architect (Cursor / Claude / Astra)**:
  - Thẩm quyền cao nhất về kiến trúc hệ thống, tech stack, data contracts và schemas.
  - Phụ trách lập `.agents/specs/[feature]/spec.md`, `plan.md`, `contracts/`, `tasks.md`.
  - Giữ vai trò Gatekeeper: Duyệt (Sign-off) cuối cùng trên Git Diff và `walkthrough.md` trước khi đóng task hoặc merge code.
  - **HẠN CHẾ**: Không trực tiếp viết mã triển khai chi tiết; bàn giao task cho Tier 2.
- **Tier 2 — Senior Software Engineer / Coder (Antigravity / Gemini)**:
  - Thẩm quyền triển khai mã nguồn thực tế (Hands-on Implementation).
  - Nhận nhiệm vụ từ `.agents/specs/[feature]/tasks.md` và tuân thủ 100% contracts trong `plan.md`.
  - Kỷ luật: Docker-First, 15-Minute Rule (≤ 3 files/task), Atomic Commits, tạo `walkthrough.md`.
  - **HẠN CHẾ**: Tuyệt đối không tự ý thay đổi API contracts, database schema mà không có sự phê duyệt của Tier 1.
- **Tier 3 — QA Lead / Automation Test Runner (ChatGPT + Antigravity CLI)**:
  - Thẩm quyền kiểm định chất lượng độc lập.
  - Viết kịch bản test (`tests/`), chạy kiểm thử tự động, lint, build trong Docker qua Antigravity CLI (`agy run`).
  - Lập `qa_report.md` (khi PASS) hoặc `bug_report.md` phân cấp mức độ P0-P3 (khi FAIL) để Tier 2 refactor/vá lỗi.
- **Tier 4 (Support) — Junior Pair-Programmer / Local Inspector (Codex Extension)**:
  - Hỗ trợ gõ nhanh (inline auto-complete), soát lỗi cú pháp nhanh tại chỗ trong IDE.
  - Sinh mock data hoặc unit test boilerplate nhỏ khi Coder cần.

## §7 Strict Slash Command Rules (CẤM NHẦM LẪN /goal)
- **FORBIDDEN**: Tự tiện kích hoạt, gợi ý hoặc suy diễn sang chế độ `/goal` khi người dùng chỉ đề cập đến mục tiêu ("mục tiêu là...", "goal của dự án là...") hoặc không có yêu cầu bằng văn bản rõ ràng.
- **Định nghĩa `/goal`**: `/goal` là lệnh đặc thù chỉ dùng khi User muốn Agent chạy autonomous không dừng (ví dụ chạy qua đêm) và chấp nhận agent tự lặp lại các bước kiểm thử/kiểm toán.
- **Quy tắc hoàn thành task**: Mọi công việc thông thường PHẢI kết thúc tuần tự bằng báo cáo `walkthrough.md`, cập nhật checklist trong `tasks.md` và tạo Git Commit. CẤM tự ý kích hoạt vòng lặp `/goal` làm treo quy trình hoặc hao tốn token không cần thiết.
