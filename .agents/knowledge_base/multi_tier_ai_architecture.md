# 🏛️ Multi-Tier AI Architecture & Governance Guide

Tài liệu này định nghĩa cấu trúc phân cấp, thẩm quyền, luồng bàn giao (Handoff Protocol) và các quy tắc kỷ luật cho hệ thống phát triển AI đa tầng trong dự án `bro-skills`.

---

## 1. MÔ HÌNH PHÂN CẤP 4 TẦNG (4-TIER HIERARCHY)

```
┌────────────────────────────────────────────────────────────────────────┐
│  Tier 1 (Highest): Tech Lead & System Architect                       │
│  Thực thể: Cursor (Claude 3.5 / 3.7 Sonnet) / Astra                   │
│  Trách nhiệm: Spec, Architecture, Data Contracts, Sign-off Gatekeeper  │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ Bàn giao: spec.md, plan.md, tasks.md, contracts/
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│  Tier 2: Senior Software Engineer / Coder                             │ ◄── Tier 4: Codex
│  Thực thể: Antigravity (Gemini 2.5 / Pro Engine)                      │     (Inline Auto-complete,
│  Trách nhiệm: Hands-on Coding, Docker-First, Atomic Commits            │      Mock Data)
└───────────────────┬───────────────────────────────▲────────────────────┘
                    │ Bàn giao diff & walkthrough   │ Vá lỗi theo Bug Report
                    ▼                               │
┌───────────────────────────────────────────────────┴────────────────────┐
│  Tier 3: QA Lead & Automation Test Runner                              │
│  Thực thể: ChatGPT + Antigravity CLI (`agy`)                           │
│  Trách nhiệm: Viết Test Suite, Chạy CLI kiểm thử, Lập Bug Report P0-P3 │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. MA TRẬN THẨM QUYỀN (RACI MATRIX)

| Nhiệm vụ / Hoạt động | Tier 1: Cursor (Claude) | Tier 2: Antigravity (Gemini) | Tier 3: ChatGPT + CLI | Tier 4: Codex |
| :--- | :---: | :---: | :---: | :---: |
| **Brainstorm & Làm rõ nghiệp vụ** | **A / R** | I | C | I |
| **Định nghĩa `spec.md` & User Stories** | **A / R** | I | C | I |
| **Thiết kế Architecture, Schema & Contracts** | **A / R** | C (Tuân thủ) | I | I |
| **Bẻ nhỏ Atomic `tasks.md` (15-Min Rule)** | **A / R** | I | I | I |
| **Viết mã nguồn triển khai (Implementation)** | C (Giám sát) | **A / R** | I | S (Inline hint) |
| **Thực thi trong Docker & Atomic Git Commits** | I | **A / R** | I | I |
| **Viết Test Suite & Edge-case Testing** | C | I | **A / R** | S (Mock data) |
| **Chạy Lint, Build & Automation Test** | I | I | **A / R** | I |
| **Lập Bug Report (P0 - P3)** | I | C (Sửa theo report) | **A / R** | I |
| **Code Review khắt khe & Ký duyệt (Sign-off)** | **A / R** | C | I | I |

> **Ghi chú**: **A** = Accountable (Chịu trách nhiệm cao nhất), **R** = Responsible (Người thực hiện chính), **C** = Consulted (Được tham vấn/tuân thủ), **I** = Informed (Nhận thông tin), **S** = Support (Hỗ trợ).

---

## 3. CẤU TRÚC LƯU TRỮ VÀ GIAO TIẾP ARTIFACTS

Mọi sự phối hợp giữa các Tier đều diễn ra thông qua thư mục `.agents/specs/[feature-name]/`:

```
.agents/specs/feature-name/
├── spec.md             # [Tier 1 tạo] Đặc tả yêu cầu, User Scenarios, Success Criteria
├── plan.md             # [Tier 1 tạo] System Architecture, ADR, Tech Stack, Dependencies
├── contracts/          # [Tier 1 tạo] Chốt cứng Type definitions, Schemas, API contracts
│   ├── types.ts
│   └── openapi.yaml
├── tasks.md            # [Tier 1 tạo] Danh sách Task nguyên tử (TASK-01, TASK-02...)
├── walkthrough.md      # [Tier 2 tạo] Tổng kết những file đã code, kết quả test local
├── bug_report.md       # [Tier 3 tạo - nếu test fail] Phân loại Severity P0-P3, repro steps
├── qa_report.md        # [Tier 3 tạo - khi test pass 100%] Bằng chứng kiểm thử hoàn thành
└── signoff.md          # [Tier 1 tạo] Quyết định đóng task và cho phép merge code
```

---

## 4. QUY TRÌNH BÀN GIAO (HANDOFF PROTOCOL)

### Pha 1: Tech Lead (Cursor / Claude) ban hành hợp đồng
1. Tiếp nhận bài toán, kích hoạt `/02-speckit.specify` và `/04-speckit.plan`.
2. Khóa cứng các cấu trúc dữ liệu trong `contracts/` (API interface, Prisma schema, DTOs).
3. Chia việc trong `tasks.md` theo **15-Minute Rule**: mỗi task chỉ tác động tối đa 3 file.
4. Commit Git: `chore(spec): define architecture and tasks for [feature]`.

### Pha 2: Senior Coder (Antigravity / Gemini) thi công mã nguồn
1. Mở Antigravity, đọc trực tiếp `tasks.md` và `contracts/`.
2. **Kỷ luật cốt lõi**:
   - Chỉ giải quyết đúng task đang mở.
   - KHÔNG tự ý sửa types hoặc schema đã ban hành.
   - Code đầy đủ, không để placeholder hoặc code demo.
   - Mọi thao tác build/chạy đều thực hiện trong Docker container.
3. Sau mỗi task hoàn thành:
   - Đánh dấu `[x]` vào `tasks.md`.
   - Tạo Atomic Commit theo chuẩn Conventional Commits: `feat(scope): implement component`.
4. Khi hoàn thành toàn bộ tasks:
   - Tạo file `walkthrough.md` liệt kê các thay đổi và log kiểm tra local.

### Pha 3: QA Lead (ChatGPT + Antigravity CLI) kiểm định độc lập
1. ChatGPT đọc `spec.md` và `walkthrough.md`, thiết kế test cases (happy path + edge cases).
2. Dùng Antigravity CLI (`agy run`) hoặc script headless `.agents/scripts/run-qa.ps1` chạy kiểm thử trong Docker:
   - Linting, Type-checking, Unit/Integration tests, Container security check.
3. **Phân loại kết quả**:
   - **FAIL**: Lập `bug_report.md` phân cấp:
     - **P0 (Blocker)**: Lỗi crash, sập build, lộ bí mật/credentials.
     - **P1 (Critical)**: Sai lệch contract/schema hoặc logic cốt lõi của `spec.md`.
     - **P2 (Major)**: Lỗi edge-case, validation thiếu sót, UI vỡ.
     - **P3 (Minor)**: Typo, format code, warning nhỏ.
     -> Trả lại cho Antigravity (Tier 2) kích hoạt `/speckit.debug` để refactor.
   - **PASS**: Lập `qa_report.md` với bằng chứng 100% test suites pass.

### Pha 4: Tech Lead (Cursor / Claude) thẩm định & Sign-off
1. Claude xem xét `qa_report.md` và thực hiện Code Review trên `git diff`.
2. Kiểm tra tính tuân thủ với Hiến pháp `.agents/memory/constitution.md`.
3. Nếu đạt chuẩn: Xuất `signoff.md`, hoàn tất tính năng và sẵn sàng release.

---

## 5. QUY TẮC NGHIÊM NGẶT VỀ LỆNH `/goal` (STRICT SLASH COMMAND POLICY)

> [!CAUTION]
> **CẤM NHẦM LẪN HOẶC TỰ TIỆN KÍCH HOẠT LỆNH `/goal`**

1. **Bản chất của `/goal`**:
   - `/goal` là lệnh chuyển Agent sang trạng thái **Autonomous Loop** chạy liên tục, tự động lặp kiểm toán và kiểm thử mà không dừng lại cho đến khi đạt mục tiêu lớn (dùng cho tác vụ chạy nền qua đêm).
2. **Hành vi bị cấm**:
   - CẤM Agent tự động gợi ý kích hoạt `/goal` khi người dùng chỉ trao đổi thông thường về mục tiêu phát triển.
   - CẤM suy diễn từ khóa ngữ nghĩa ("mục tiêu của tôi là...", "goal là...") thành việc kích hoạt lệnh `/goal`.
   - CẤM mở loop `/goal` khi đang làm task thông thường.
3. **Quy trình kết thúc task chuẩn mực**:
   - Mọi task trong `bro-skills` đều có ranh giới rõ ràng: hoàn thành mã nguồn → cập nhật `tasks.md` → xuất `walkthrough.md` → Atomic Git Commit.
   - Sau khi commit và thông báo cho User, Agent PHẢI dừng lại để chờ phản hồi từ người dùng hoặc Tech Lead, tuyệt đối không tự ý kéo dài phiên làm việc.
