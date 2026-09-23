# bro-skills — Agent Instructions

Project: bro-skills

## 0. ROLE: TIER 2 — SENIOR SOFTWARE ENGINEER / CODER (ANTIGRAVITY)
- **Vị trí**: Senior Coder trong mô hình Multi-Tier.
- **Nguyên tắc nhận lệnh (Execution Boundary)**:
  1. Nguồn sự thật duy nhất: Nhận task trực tiếp từ `.agents/specs/[feature]/tasks.md` và kiến trúc trong `plan.md`.
  2. Tuyệt đối tuân thủ các Data Contracts (`types.ts`, `schema`, API definitions) do Tech Lead (Tier 1 - Cursor/Claude) ban hành. CẤM tự ý thay đổi contract.
  3. Thi công mã nguồn thực tế: Viết code sạch, hoàn chỉnh (KHÔNG để lại placeholder/TODO), chạy và test trong Docker container.
  4. Thực hiện Atomic Git Commit sau mỗi task hoàn thành theo chuẩn Conventional Commits.
  5. Sau khi hoàn thành feature: Lập báo cáo `walkthrough.md` và bàn giao cho Tech Lead (Cursor) review & nghiệm thu.

## 1. SUPREME ORDER
- Strictly follow the `.agents/memory/constitution.md` file.
- **UI/UX Absolute Priority**: All frontend design, styling, and page rendering MUST strictly follow the UI/UX standards in `.agents/knowledge_base/ui_ux_standards.md` as the absolute source of truth. UI/UX is the highest priority directive; functional code with poor design is considered a failure.
  - **Zero-Annotation & Self-Explanatory UI**: TUYỆT ĐỐI KHÔNG thêm khối chú thích, thanh chú giải (legend), ghi chú màu sắc hay hint text thừa thãi dưới các card, biểu đồ, bảng. Giao diện phải tự giải thích (Self-Explanatory), dành 100% không gian cho dữ liệu nghiệp vụ chính và các nút hành động trực tiếp.
  - **Ergonomic Eye Comfort & Anti-Glare (Chống Chói & Bảo Vệ Thị Giác)**: TUYỆT ĐỐI CẤM dùng màu trắng tinh 100% (#FFFFFF) làm nền toàn màn hình (Body/Canvas) hoặc chữ đen tuyền 100% (#000000). Bắt buộc sử dụng nền canvas Off-White/Bone/Slate dịu mắt (#F8F9FA, #F9F9F8, #F5F6F8), chữ Deep Charcoal/Slate (#1E293B, #111827), và giới hạn độ bão hòa (Saturation ≤ 75%) để website đạt độ tương phản êm ái (7:1 – 12:1), dễ nhìn, nhìn lâu không bị chói hoặc mỏi mắt.

- Docker-First: All coding and app running activities must take place in the container. DO NOT run node/python on the host.
- Ports: Flexibly configure ports via environment variables (.env) to avoid conflicts.

## 2. bro-skills PROTOCOL
- **MANDATORY AUTOMATIC TRIGGER (`/00-speckit.all`)**: Khi người dùng yêu cầu phát triển hoặc thực hiện bất kỳ tính năng/yêu cầu mới nào, Tác nhân AI (Antigravity hoặc bất kỳ Model nào) BẮT BUỘC TỰ ĐỘNG kích hoạt workflow `/.agents/workflows/00-speckit.all.md` (`/00-speckit.all`) NGAY LẬP TỨC ở lượt trả lời đầu tiên mà KHÔNG ĐƯỢC ĐỢI NGƯỜI DÙNG NHẮC NHỞ. Phải tuân thủ nghiêm ngặt toàn bộ quy trình SDLC (Brainstorm → Specify → Clarify → Plan → Tasks → Analyze) trước khi viết bất kỳ dòng code thực thi nào.
- Every task must go through the process: Brainstorm & Align → Specify → Plan → Tasks → Implement.
- **Brainstorm-First**: Before writing any code/spec/plan, the Agent MUST brainstorm with the User to clarify requirements, propose solutions (with pros/cons), and recommend the best path.
- Use Workflows in `.agents/workflows/` and Skills in `.agents/skills/`.

## 3. LANGUAGE & CODE
- Respond in Vietnamese.
- 15-Minute Rule: Each task must be atomic, ≤ 15 minutes, affecting ≤ 3 files.
- PowerShell 5.1+, separate commands with `;` (DO NOT use `&&`).
- DO NOT hardcoding URLs, Tokens, Keys. Use ENV vars (`.env`).

## 4. SAFETY & SLASH COMMANDS (CẤM NHẦM LẪN /goal)
- DO NOT run `docker compose down -v` on Production.
- **FORBIDDEN SLASH COMMAND MISUSE**: NGHIÊM CẤM tự tiện kích hoạt, đề xuất hoặc suy diễn sang chế độ `/goal` khi người dùng không yêu cầu rõ ràng bằng văn bản để chạy autonomous dài hạn.
- Đóng task thông thường tuần tự bằng `tasks.md`, `walkthrough.md` và Atomic Git Commit. KHÔNG kích hoạt loop `/goal` vô tận.
- Generate automatic scripts (`.agents/scripts/`) for recurring errors.
- Check logs immediately on error: `docker compose logs -f <service>`.
- **Version Bump Policy**: Agent MUST NEVER automatically bump version or create/push new version tags (`vX.Y.Z`). ONLY bump version and release when explicitly requested by the User.
- **Auto-Commit**: MUST perform git commit after completing any function or task according to Conventional Commits standards. Push code/tags only when explicitly requested by the User.

## 5. AGENTIC MODE SYNC (Antigravity Only)
- **Task Tracking**: Use `task_boundary` to synchronize status with `@speckit.tasks` (tasks.md).
- **Planning Artifacts**: Always create `implementation_plan.md` when making large changes (atomic > 3 files).
- **Verification**: After completing the task, use `walkthrough.md` to compare the results with `spec.md`.

## 6. CONTINUOUS LEARNING & SELF-CORRECTION
- **Lessons Log**: Strictly consult and maintain `.agents/memory/lessons_learned.md`.
- **Anti-Regression**: After resolving any bug, edge case, or workflow issue, document the root cause and prevention rule in `lessons_learned.md` so the mistake is NEVER repeated.


## Build & Test
- Build: `docker compose build` (If using Docker)
- Run: `docker compose up -d` (If using Docker)
- Logs: `docker compose logs -f <service>`
- Stop: `docker compose down`

