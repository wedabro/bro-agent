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
