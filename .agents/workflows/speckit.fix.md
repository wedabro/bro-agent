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
