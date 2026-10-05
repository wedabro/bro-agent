---
description: Conductor Feature Implementation Workflow (Spec-Driven Execution)
---

# 🚀 Workflow: conductor-implement

1. **@speckit.implement** — Thực thi task atomic từ `tasks.md` theo kiến trúc `plan.md`.
2. **@speckit.tester** — Chạy test suites trong Docker container, chứng minh kết quả PASS 100%.
3. **@speckit.reviewer** — Kiểm duyệt chất lượng code, bảo mật và chuẩn UI Anti-Glare.