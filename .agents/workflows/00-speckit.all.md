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

