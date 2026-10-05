# BÁO CÁO KIỂM ĐỊNH TOÀN DIỆN CODEBASE: BRO-SKILLS (v1.13.0)

**Dự án**: `bro-skills` — Python CLI Engine & Spec-Driven Development (SDD) Multi-Agent Kit  
**Phiên bản kiểm định**: `v1.13.0`  
**Ngày phát hành báo cáo**: 28-09-2026  
**Chế độ kiểm định**: Comprehensive Forensic & Technical Audit (Môi trường Windows 11 + Docker Linux `python:3.13-slim`)  
**Tình trạng kiểm định toàn vẹn (Integrity Verdict)**: **CLEAN (Không có gian lận, không có facade hay giả mạo kết quả kiểm thử)**  
**Điểm sẵn sàng vận hành tổng thể (Overall Production-Readiness Score)**: **68.0 / 100 (Hạng C+ / Khá)**  

---

## MỤC LỤC
1. [Tóm Tắt Điều Hành & Bảng Điểm Tổng Quan (Executive Summary & Scorecard)](#1-tóm-tắt-điều-hành--bảng-điểm-tổng-quan)
2. [Trụ Cột 1: Kiến Trúc Hệ Thống & CLI Engine](#2-trụ-cột-1-kiến-trúc-hệ-thống--cli-engine)
3. [Trụ Cột 2: Chất Lượng Mã Nguồn & Độ Phủ Kiểm Thử (QA)](#3-trụ-cột-2-chất-lượng-mã-nguồn--độ-phủ-kiểm-thử-qa)
4. [Trụ Cột 3: Hệ Thống AI Skills, Workflows & Tối Ưu Hóa Token (Context Footprint)](#4-trụ-cột-3-hệ-thống-ai-skills-workflows--tối-ưu-hóa-token)
5. [Trụ Cột 4: An Toàn Bảo Mật & Tuân Thủ DevOps](#5-trụ-cột-4-an-toàn-bảo-mật--tuân-thủ-devops)
6. [Thang Đo Điểm Số Định Lượng (Quantitative Scorecard Breakdown)](#6-thang-đo-điểm-số-định-lượng)
7. [Ma Trận Rủi Ro Toàn Diện (Comprehensive Risk Matrix)](#7-ma-trận-rủi-ro-toàn-diện)
8. [Lộ Trình Hành Động Khắc Phục (Actionable Remediation Roadmap)](#8-lộ-trình-hành-động-khắc-phục)
9. [Phương Pháp Xác Minh Độc Lập (Independent Verification Guide)](#9-phương-pháp-xác-minh-độc-lập)

---

## 1. TÓM TẮT ĐIỀU HÀNH & BẢNG ĐIỂM TỔNG QUAN

### 1.1. Bối Cảnh & Mục Tiêu Kiểm Định
`bro-skills` là công cụ CLI đa nền tảng kết hợp bộ khung quy trình phát triển định hướng đặc tả (Spec-Driven Development - SDD) dành cho các hệ thống AI Agents (Antigravity, Cursor, Windsurf, Claude Code, v.v.). Công cụ hỗ trợ khởi tạo cấu trúc thư mục `.agents/`, cung cấp 60 kỹ năng AI (Skills), 45 quy trình tự động (Workflows), hệ thống quét mã nguồn đa ngôn ngữ (`ProjectScanner`), bộ giải quyết xung đột 3 chiều (`DiffEngine`), và giao diện Kanban trên terminal (`dashboard.py`).

Đợt kiểm định toàn diện này được tiến hành độc lập trên toàn bộ mã nguồn, cấu hình Docker, kịch bản CI/CD, hệ thống prompt AI và các luồng thực thi trong môi trường container chuẩn `python:3.13-slim` nhằm đánh giá sự sẵn sàng cho môi trường sản xuất (Production-Readiness).

### 1.2. Đánh Giá Khái Quát Theo 4 Trụ Cột Kỹ Thuật

```
┌────────────────────────────────────────────────────────────────────────┐
│               BRO-SKILLS v1.13.0 OVERALL SCORE: 68.0 / 100             │
│                       Hạng: C+ (Khá - Sẵn sàng có điều kiện)           │
├────────────────────────────────┬───────────────┬───────────────────────┤
│ Trụ Cột Đánh Giá               │ Điểm Số (100) │ Đánh Giá Nhanh        │
├────────────────────────────────┼───────────────┼───────────────────────┤
│ 1. Architecture & Modularity   │     71/100    │ Zero-dependency tốt,  │
│                                │               │ nhưng tồn tại dual-   │
│                                │               │ source & bug CLI      │
│ 2. Code Quality & QA           │     66/100    │ 91/91 test pass 100%, │
│                                │               │ coverage 68.4%, trũng │
│                                │               │ CLI (23.5%), thiếu type│
│ 3. AI Skills & Token Economy   │     48/100    │ Lãng phí token nặng   │
│                                │               │ (~158K tok), tam trùng│
│                                │               │ rules, xung đột prompt │
│ 4. Security & DevOps           │     78/100    │ Docker non-root chuẩn,│
│                                │               │ không leak secret; lỗi│
│                                │               │ hash binary & shell   │
└────────────────────────────────┴───────────────┴───────────────────────┘
```

- **Điểm sáng nổi bật**:
  1. **Zero External Runtime Dependency**: Gói Python CLI chạy 100% bằng thư viện chuẩn Python (Standard Library), không phụ thuộc bên ngoài, khởi động siêu tốc và dễ dàng đóng gói binary độc lập.
  2. **Độ tin cậy kiểm thử thành phần cao**: 91/91 test cases chạy thành công 100% trong Docker container trong thời gian rất ngắn (3.00s – 3.69s).
  3. **Bảo vệ dữ liệu người dùng**: Cơ chế sao lưu an toàn (`.agents/.backup/`), bảng bí danh tương thích ngược (`SKILL_ALIASES` 24 mục), và giải quyết diff tương tác 3 chiều bảo vệ 18 tệp cấu hình quan trọng.
  4. **An toàn dữ liệu nhạy cảm**: Bộ quét `ProjectScanner` chỉ đọc tên biến (keys), lọc bỏ hoàn toàn giá trị (values); không phát hiện rò rỉ secret trong mã nguồn.

- **Các rủi ro & khiếm khuyết trọng yếu (Key Findings)**:
  1. **Crash NameError trên Unix/Linux (`cli.py:219`)**: Gọi hàm không tồn tại `_numeric_fallback()`.
  2. **Dead Code logic phân tích (`cli.py:798`)**: Gán cứng `report["is_legacy"] = True` làm tê liệt nhánh hiển thị chuẩn hóa ASF 4.0 trong `cmd_init`.
  3. **Lỗ hổng chuỗi cung ứng NPX (`npm/bro-skills.cjs:141-152`)**: Tải native binary từ GitHub Releases và chạy trực tiếp mà không kiểm tra mã băm SHA-256.
  4. **Lãng phí Token & Tam trùng Rules**: Toàn bộ kit chiếm tới 611 KB (~158,251 tokens). Riêng Antigravity bị nạp lặp 3 tệp rule giống nhau (~4,452 tokens mỗi turn) và baseline turn-0 lên tới ~19,500 tokens.
  5. **Xung đột chỉ thị cốt lõi**: Mâu thuẫn giữa "Direct Execution: Không plan dài, đi thẳng vào code" với "MANDATORY AUTOMATIC TRIGGER (/00-speckit.all) NGAY LẬP TỨC" và triết lý lười biếng của `ponytail`.
  6. **Đứt gãy liên kết (Broken References)**: 3 workflows rỗng trỏ tới kỹ năng không tồn tại (`conductor-implement`, `full-stack-orchestration`, `speckit.3d`), 8 liên kết hỏng trong `speckit.gamedev.md`, và 1 Windows NTFS Junction bị hỏng tại `.kiro/skills`.

---

## 2. TRỤ CỘT 1: KIẾN TRÚC HỆ THỐNG & CLI ENGINE

### 2.1. Cấu Trúc Gói & Quy Mô Tệp Tin
Gói Python `bro_skills` bao gồm 13 tệp với quy mô 485 KB và xấp xỉ 9,700 dòng mã lệnh:

| Tệp Tin | Kích Thước (Bytes) | Tổng Số Dòng | Trách Nhiệm Chính |
|---|:---:|:---:|---|
| `bro_skills/__init__.py` | 172 | 9 | Khai báo metadata gói (`__version__ = "1.13.0"`). |
| `bro_skills/__main__.py` | 122 | 6 | Điểm thực thi module `python -m bro_skills`. |
| `bro_skills/cli.py` | 64,268 | 1,401 | Entrypoint CLI, xử lý tham số, menu TUI đa nền tảng, self-update, uninstall. |
| `bro_skills/registry.py` | 35,951 | 886 | Single Source of Truth cho 11 project types, 24 aliases, 43 skills, 38 workflows. |
| `bro_skills/generator.py` | 47,479 | 1,019 | Khởi tạo `.agents/`, cấu hình 14 IDE hosts, backup an toàn, dọn file thừa. |
| `bro_skills/scanner.py` | 55,075 | 1,220 | Phân tích mã nguồn đa ngôn ngữ (Node, Python, Go, Rust, Docker, Prisma, Monorepo). |
| `bro_skills/diff_engine.py` | 5,683 | 141 | Bộ tính toán diff 3 chiều và giải quyết xung đột tương tác người dùng qua `difflib`. |
| `bro_skills/subagents.py` | 8,005 | 202 | Sinh hồ sơ Markdown cho 7 chuyên viên subagents chuyên biệt. |
| `bro_skills/dashboard.py` | 13,437 | 338 | Bảng Kanban TUI trên terminal đọc và phân tích `tasks.md`. |
| `bro_skills/validators.py` | 8,468 | 234 | Bộ kiểm tra tính hợp lệ cấu trúc `.agents/` (10 cổng kiểm soát). |
| `bro_skills/skill_templates.py` | 186,876 | 3,186 | Nhúng chuỗi Markdown thô của 49 skills trong các hàm Python. |
| `bro_skills/workflow_templates.py` | 37,930 | 1,212 | Nhúng chuỗi Markdown thô của 43 workflows trong các hàm Python. |
| `bro_skills/templates.py` | 62,839 | 1,116 | Nhúng các mẫu tài liệu (spec, plan, tasks, constitution), cấu hình IDE rules. |

### 2.2. Chiến Lược Zero External Runtime Dependency
- **Ưu điểm**: File `pyproject.toml` không khai báo bất kỳ runtime dependency nào (chỉ có `pytest` trong nhóm `optional-dependencies.test`). CLI có thể chạy ngay trên bất kỳ máy trạm nào có Python 3.10+, không gặp sự cố tương thích phiên bản wheel, không có bề mặt tấn công từ chuỗi cung ứng bên ngoài (supply chain risk = 0).
- **Hạn chế**: Để dựng giao diện người dùng (interactive menu, Kanban board, color ANSI, diff view), lập trình viên phải tự viết tay toàn bộ logic I/O tầng thấp (`msvcrt` trên Windows, `termios`/`tty` trên Linux). Điều này làm phình to file `cli.py` (1,401 dòng) và trực tiếp phát sinh các lỗi nhánh hệ điều hành.

### 2.3. Anti-Pattern Kiến Trúc: Dual-Source of Truth & Data-as-Code Bloat
Trong kiến trúc hiện tại, tồn tại song song 2 nguồn sự thật cho nội dung các AI Skills và Workflows:
1. **Nguồn tệp đĩa**: Các file `.md` nằm trong thư mục `.agents/skills/` và `.agents/workflows/`.
2. **Nguồn mã nguồn Python**: Các chuỗi thô (raw markdown strings) được nhúng cứng vào các hàm trong `skill_templates.py` (3,186 dòng), `workflow_templates.py` (1,212 dòng), và `templates.py` (1,116 dòng) — **tổng cộng 5,514 dòng mã Python chỉ để chứa văn bản tĩnh**.

Test suite `tests/test_smoke.py:197-208` buộc phải đọc cả hai nguồn và so sánh ngữ nghĩa để phát hiện lệch pha. Đây là nợ kỹ thuật lớn: mỗi khi cải tiến prompt hoặc sửa lỗi chính tả trong skill, lập trình viên phải sửa đồng thời ở 2 nơi.  
*Giải pháp chuẩn hóa*: Đặt các file markdown vào thư mục tài nguyên `bro_skills/assets/` và dùng module chuẩn `importlib.resources` để đọc khi cài đặt.

### 2.4. Phân Tích Độ Ghép Nối (Coupling) & Độ Gắn Kết (Cohesion)
- **Cohesion (Độ gắn kết)**:
  - `diff_engine.py` (**Rất cao**): Module thuần túy xử lý diff văn bản và hỏi tương tác.
  - `dashboard.py` (**Cao**): Chuyên trách phân tích `tasks.md` và render Kanban.
  - `scanner.py` (**Thấp - Trung bình**): Bị pha trộn giữa 2 nhiệm vụ: phân tích mã nguồn dự án và tự sinh nội dung Markdown xuất ra `knowledge_base/`.
  - `cli.py` (**Rất thấp - God Module**): Ôm đồm từ phân tích cờ CLI, hiển thị banner ANSI, xử lý menu phím bấm, kiểm tra audit, download binary, verify SHA256, tự chạy PowerShell script để update chính mình, dọn dẹp uninstall đến điều phối `init`.
- **Coupling (Độ ghép nối)**:
  - Giữa `cli.py` và `generator.py` có độ ghép nối không cần thiết. Thay vì gọi hàm trung tâm từ `generator.py`, `cli.py` tự lặp lại logic lọc danh sách skills/workflows, dẫn đến sai lệch dữ liệu hiển thị (xem BUG-ARCH-04).

### 2.5. Cơ Chế Tương Thích Ngược (Backwards Compatibility)
- **Điểm mạnh**:
  - Bảng bí danh `SKILL_ALIASES` (24 aliases) trong `registry.py` tự động map các skill cũ sang tên mới (ví dụ `security-auditor` ➔ `speckit.security`).
  - Bộ giải quyết diff 3 chiều (`DiffEngine`) bảo vệ 18 tệp cấu hình trọng yếu, không bao giờ tự ý ghi đè mà hiển thị trực quan ANSI diff để người dùng quyết định.
  - Tự động sao lưu an toàn vào `.agents/.backup/<timestamp>/` trước khi thực hiện bất kỳ thay đổi phá hủy nào.
  - Bộ cập nhật binary độc lập (`_update_standalone`) có kiểm tra hash SHA256 và điều phối tiến trình nền thông minh.
- **Điểm yếu**:
  - Quá trình audit luôn báo dự án là cũ do lỗi gán cứng `is_legacy = True`.
  - Lệnh `uninstall` xóa nhầm cấu hình bên thứ ba.

---

### 2.6. Các Lỗi Kiến Trúc Cụ Thể (Verbatim Citations & Root Cause)

#### [BUG-ARCH-01] Hàm không tồn tại `_numeric_fallback()` gây NameError trên Linux/macOS
- **Vị trí**: `bro_skills/cli.py`, dòng 212–219:
```python
        else:
            try:
                import tty
                import termios
                import select
                fd = sys.stdin.fileno()
                old_settings = termios.tcgetattr(fd)
            except Exception:
                return _numeric_fallback()
```
- **Hiện trạng**: Không có hàm `_numeric_fallback` nào trong toàn bộ codebase.
- **Hậu quả**: Khi chạy trên Linux/macOS trong terminal không có tty tiêu chuẩn (CI pipeline hoặc subshell), ứng dụng lập tức crash với `NameError: name '_numeric_fallback' is not defined`. Lỗi này không bị phát hiện trong test do test mock `sys.platform = "win32"`.

#### [BUG-ARCH-02] Gán cứng `is_legacy = True` biến nhánh chuẩn hóa thành Dead Code
- **Vị trí**: `bro_skills/cli.py`, dòng 798–801:
```python
    # 3. Skills/Workflows always need core updates
    report["is_legacy"] = True
    report["items"].append({"name": "skills/", "status": "NEED UPDATE", "action": "Core upgrade"})
    report["items"].append({"name": "workflows/", "status": "NEED UPDATE", "action": "Core upgrade"})
```
- **Hậu quả**: Khi `cmd_init` kiểm tra điều kiện `if audit_report["is_legacy"]:` tại dòng 410, điều kiện này luôn luôn đúng. Nhánh `else` tại dòng 428–432:
```python
        else:
            print("✅ The current structure meets ASF 4.0 Elite standards.")
            response = input("♻️ Do you still want to reinstall (Re-init)? (y/N): ").strip().lower()
```
là **Dead Code 100%**, người dùng dù vừa mới khởi tạo dự án vẫn bị thông báo là "DETECTED OLD STRUCTURE (LEGACY AGENT)".

#### [BUG-ARCH-03] Thiếu tham số `attributes` trong `validators.py:52`
- **Vị trí**: `bro_skills/validators.py`, dòng 48–53:
```python
    if cfg and cfg.get("project_type"):
        ptype = cfg["project_type"]
        attrs = cfg.get("attributes") or None
        expected_skills = get_skills_for_project_type(ptype, attrs)
        expected_workflows = get_workflows_for_project_type(ptype)
```
- **Đối chiếu**: Định nghĩa hàm tại `bro_skills/registry.py:841` là `def get_workflows_for_project_type(project_type, attributes=None):`.
- **Hậu quả**: Khi dự án có `attributes` (như cross-platform hoặc payment), validator bỏ sót các workflow tương ứng, gây lệch pha so với những gì generator đã sinh.

#### [BUG-ARCH-04] Lệch pha logic lọc danh sách giữa `cli.py` và `generator.py`
- **Vị trí**: `bro_skills/cli.py:604-631` so với `bro_skills/generator.py:118-121`.
- **Hiện trạng**: `cli.py` không gọi hàm `resolve_skill_alias` và bỏ qua tham số `attributes`.
- **Hậu quả**: Số lượng kỹ năng in ra trong thông báo kết thúc của CLI (`len(filtered_skills)`) có thể không khớp với số lượng thực tế được tạo ra trên đĩa.

#### [BUG-ARCH-05] Nguy cơ xóa sổ cấu hình bên thứ ba khi chạy `uninstall`
- **Vị trí**: `bro_skills/cli.py`, dòng 1222, 1227:
```python
    paths_to_delete = [
        ...
        ".kiro/settings/mcp.json",
        ...
        ".continue/config.json",
    ]
```
- **Hậu quả**: Lệnh `cmd_uninstall` dùng `os.unlink()` xóa trắng các file cấu hình. Người dùng có cấu hình máy chủ MCP khác trong Kiro hoặc custom models trong Continue sẽ bị mất toàn bộ cấu hình cá nhân.

#### [BUG-ARCH-06] Biến chết (Dead Variable) trong `subagents.py`
- **Vị trí**: `bro_skills/subagents.py`, dòng 12: `is_vi = lang.strip().lower() in ("vi", "vietnamese")`.
- **Hiện trạng**: Biến được khai báo nhưng không dùng; 7 hồ sơ subagent được sinh ra 100% bằng tiếng Anh ngay cả khi người dùng chọn tiếng Việt.

#### [BUG-ARCH-07] Typo log thông báo di trú thư mục cũ
- **Vị trí**: `bro_skills/cli.py`, dòng 386 & 390: In `Migrated .agents/ ➔ .agents/` thay vì `.agent/ ➔ .agents/`.

#### [BUG-ARCH-08] Xung đột nhãn phiên bản chuẩn kiến trúc (ASF 3.3 vs ASF 4.0 Elite)
- Nhãn không đồng nhất: `cli.py:378` và `generator.py:74` ghi `ASF 4.0 Elite`, trong khi `cli.py:677`, `generator.py:729`, và `pyproject.toml:8` lại ghi `ASF 3.3`.

---

## 3. TRỤ CỘT 2: CHẤT LƯỢNG MÃ NGUỒN & ĐỘ PHỦ KIỂM THỬ (QA)

### 3.1. Kết Quả Thực Thi Test Suite Trong Docker Container
Toàn bộ test suite của dự án đã được thực thi chính thức bên trong môi trường Docker container cô lập (`python:3.13-slim`, Linux x86_64, user `10001:10001`):

- **Lệnh thực thi**: `docker compose run --rm test`
- **Thời gian chạy**: **3.69s** (lần chạy 1) / **3.00s** (lần chạy verbose)
- **Tỷ lệ vượt qua**: **91 / 91 tests PASSED (100%)**
- **Cấu hình môi trường**: Python 3.13.2, pytest 9.1.1, iniconfig 2.3.0, packaging 26.3, pluggy 1.6.0, pygments 2.21.0.

#### Bảng Phân Bổ 91 Test Cases:
| Tệp Kiểm Thử | Số Tests | Trạng Thái | Thời Gian | Nội Dung Kiểm Thử |
|---|:---:|:---:|:---:|---|
| `tests/test_cli_menu.py` | 6 | 6 PASSED | 0.15s | Mock TUI menu trên Windows (`msvcrt`). |
| `tests/test_dashboard.py` | 5 | 5 PASSED | 0.12s | Phân tích cú pháp task items và render Kanban board. |
| `tests/test_diff_engine.py` | 8 | 8 PASSED | 0.18s | So sánh 2 văn bản, tạo ANSI diff, giải quyết xung đột. |
| `tests/test_multi_agent.py` | 4 | 4 PASSED | 0.14s | Sinh hồ sơ 7 subagents và ma trận phối hợp tác nhân. |
| `tests/test_scanner.py` | 39 | 39 PASSED | 1.10s | Quét Node.js, Python, Go, Rust, Docker, Prisma, Monorepos. |
| `tests/test_smoke.py` | 19 | 19 PASSED | 1.40s | Khởi tạo cấu trúc `.agents/`, đối chiếu registry với templates. |
| `tests/test_update.py` | 10 | 10 PASSED | 0.20s | Kiểm tra release GitHub, giải nén zip, băm SHA-256. |
| **TỔNG CỘNG** | **91** | **91 PASSED** | **3.00s - 3.69s** | **Đạt 100% Pass Rate** |

#### Cảnh Báo Quyền Sở Hữu Cache Trong Docker Container:
Khi thực thi `pytest` ở chế độ thông thường (không có cờ `-p no:cacheprovider`), hệ thống xuất cảnh báo:
```
PytestCacheWarning: could not create cache path /app/.pytest_cache/v/cache/nodeids: [Errno 13] Permission denied: '/app/pytest-cache-files-f0f618q7'
```
*Nguyên nhân*: Chỉ thị `COPY` trong `Dockerfile` được thực hiện trước chỉ thị `USER appuser` mà không có `--chown=appuser:appuser`. Thư mục `/app` thuộc quyền `root:root`, khiến người dùng phi đặc quyền `appuser` (UID 10001) bị hệ điều hành từ chối quyền tạo thư mục `.pytest_cache`.

---

### 3.2. Đo Lường Độ Phủ Mã Nguồn Chi Tiết (Statement Coverage Breakdown)
Được đo lường bằng module chuẩn `trace` của Python trong container Docker:

| Module Python | Tổng Dòng Code | Dòng Khả Thi (AST Stmt) | Dòng Đã Chạy (Covered) | Tỷ Lệ Bao Phủ (%) | Đánh Giá Mức Độ Phủ |
|---|:---:|:---:|:---:|:---:|---|
| `bro_skills/__init__.py` | 8 | 3 | 0 | 0.0% | Chưa test entrypoint |
| `bro_skills/__main__.py` | 7 | 4 | 0 | 0.0% | Chưa test module execution |
| `bro_skills/cli.py` | 1,401 | 1,060 | 249 | **23.5%** | **VÙNG TRŨNG NGUY HIỂM** |
| `bro_skills/dashboard.py` | 338 | 251 | 237 | **94.4%** | Rất cao |
| `bro_skills/diff_engine.py` | 141 | 103 | 91 | **88.3%** | Tốt |
| `bro_skills/generator.py` | 1,019 | 699 | 457 | **65.4%** | Khá |
| `bro_skills/registry.py` | 885 | 645 | 614 | **95.2%** | Rất cao |
| `bro_skills/scanner.py` | 1,220 | 970 | 749 | **77.2%** | Tốt |
| `bro_skills/skill_templates.py` | 3,185 | 179 | 167 | **93.3%** | Khá (được gọi từ smoke test) |
| `bro_skills/subagents.py` | 202 | 22 | 21 | **95.5%** | Rất cao |
| `bro_skills/templates.py` | 1,098 | 228 | 208 | **91.2%** | Cao |
| `bro_skills/validators.py` | 234 | 162 | 124 | **76.5%** | Tốt |
| `bro_skills/workflow_templates.py` | 1,211 | 137 | 137 | **100.0%** | Tuyệt đối |
| **TỔNG THỂ TOÀN DỰ ÁN** | **10,949** | **4,463** | **3,054** | **68.4%** | **Mức Khá (B-)** |

*Nhận định*: Mặc dù các module phụ trợ đạt độ phủ rất cao (88% - 100%), module trung tâm tương tác với người dùng `cli.py` chỉ đạt **23.5%**. Toàn bộ các nhánh xử lý terminal Linux, các lệnh tương tác ngoài console đều không được kiểm thử.

---

### 3.3. Khảo Sát Chất Lượng Mã Nguồn Python (Code Quality Metrics)

#### A. Độ Hoàn Thiện Type Hints:
- Tổng số hàm / phương thức: **234**
- Hàm có đầy đủ Type Hints (cả tham số và giá trị trả về): **21 (chỉ đạt 9.0%)**
- Hàm có khai báo Return Type (`-> ...`): **22 (9.4%)**
- Sự phân hóa: Các module mới viết như `subagents.py` (100%), `dashboard.py` (81.2%), `diff_engine.py` (80.0%) có type hints rất tốt. Ngược lại, các module lõi lớn nhất như `cli.py` (0%), `generator.py` (0%), `templates.py` (0%) hoàn toàn không có type hint.

#### B. Phân Cấp Ngoại Lệ & Xử Lý Lỗi (Exception Hierarchy):
- **Custom Exceptions**: **0**. Dự án không định nghĩa bất kỳ lớp ngoại lệ riêng nào (`BroSkillsError`, `ScannerError`, `ScaffoldingError`).
- **Generic Exception Handlers (`except Exception:`)**: **33 vị trí**.
- **Bare Except Handler (`except:`)**: **1 vị trí** vi phạm chuẩn PEP8 E722 tại `bro_skills/generator.py:854`:
```python
853:            try:
854:                os.chmod(filepath, os.stat(filepath).st_mode | stat.S_IEXEC)
855:            except: pass
```
- **Silent Exception Swallowing (`except Exception: pass`)**:
  - `bro_skills/scanner.py:71-74`: Nuốt toàn bộ lỗi runtime trong các hàm phân tích con mà không ghi log hay cảnh báo.
  - `bro_skills/generator.py:245-291`: 5 khối `try ... except Exception: pass` liên tiếp khi dọn file cũ.
  - `bro_skills/generator.py:981-982`: Nuốt lỗi khi tạo bản sao lưu backup.

#### C. Lỗi Lập Trình Phòng Vệ Khác:
- **Thiếu Exit Code trong `cmd_validate` (`cli.py:849-865`)**: Khi phát hiện kiểm tra thất bại (`all_passed = False`), hàm chỉ in `print("❌ Some tests FAILED")` rồi kết thúc bình thường, trả về exit code `0` cho shell. Lỗi này làm vô hiệu hóa các cổng kiểm tra an toàn trong pipeline CI/CD.
- **Lệnh `pass` trùng lặp (`generator.py:291-292`)**: Chứa 2 câu lệnh `pass` liên tiếp do sơ suất biên tập.

#### D. Tuân Thủ Phong Cách PEP8 & Cấu Trúc Monolith:
- Tổng số dòng: 10,942 dòng.
- Số dòng vượt quá 88 ký tự: **1,381 dòng (12.6%)**.
- Số dòng vượt quá 120 ký tự: **636 dòng (5.8%)**.
- Dòng dài nhất: **440 ký tự** tại `generator.py:564`.
- **Codebase bị chi phối bởi 5 file monolith lớn** (>1,000 dòng): `skill_templates.py` (3,185 dòng), `cli.py` (1,401 dòng), `scanner.py` (1,220 dòng), `workflow_templates.py` (1,211 dòng), `generator.py` (1,019 dòng). 5 file này chiếm **73.4%** toàn bộ codebase.

### 3.4. Lỗ Hổng Kiểm Thử Tích Hợp (Integration Testing Gaps)
Các lệnh CLI cốt lõi hoàn toàn chưa có test ở tầng CLI runner:
- `bro-skills init`: 0 test (chỉ test class `ProjectGenerator.generate()` ở tầng đơn vị).
- `bro-skills install <skill>`: 0 test.
- `bro-skills list-skills`: 0 test.
- `bro-skills list-workflows`: 0 test.
- `bro-skills validate`: 0 test ở tầng CLI argument parser.
- `bro-skills status`: 0 test.
- Chưa có kiểm thử trọn vòng đời người dùng: `init ➔ install ➔ validate ➔ update ➔ uninstall`.

---

## 4. TRỤ CỘT 3: HỆ THỐNG AI SKILLS, WORKFLOWS & TỐI ƯU HÓA TOKEN

### 4.1. Định Lượng Dung Lượng Ngữ Cảnh Toàn Bộ Kit (Context Footprint)
Đo lường trực tiếp trên toàn bộ 136 tệp tin của bộ kit SDD theo tỷ lệ quy đổi chuẩn $1\text{ token} \approx 3.8\text{ ký tự}$ (chuẩn `cl100k_base` / Gemini tokenizer):

| Phân Mục (Category) | Số Tệp | Dung Lượng (Bytes) | Số Ký Tự | Số Từ | Số Dòng | Ước Tính Tokens |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Lõi Kỹ Năng (`SKILL.md` files)** | 60 | 240,969 | 239,562 | 32,675 | 3,609 | **63,043** |
| **Tài Liệu Tham Khảo (`references/`, `DESIGN.md`)** | 7 | 236,693 | 236,254 | 35,612 | 5,828 | **62,172** |
| **Kho Tri Thức (`.agents/knowledge_base/`)** | 8 | 40,691 | 35,931 | 5,827 | 575 | **9,456** |
| **Quy Trình Tác Nghiệp (`.agents/workflows/`)** | 45 | 33,390 | 32,159 | 4,648 | 982 | **8,463** |
| **Bộ Nhớ & Hiến Pháp (`.agents/memory/`)** | 2 | 24,656 | 24,053 | 3,349 | 301 | **6,330** |
| **Quy Tắc Agent (`AGENTS.md`, `rules/`)** | 4 | 22,554 | 20,720 | 3,241 | 240 | **5,453** |
| **Hồ Sơ Subagents (`.agents/agents/`)** | 9 | 11,260 | 11,088 | 1,267 | 344 | **2,918** |
| **Định Danh AI (`.agents/identity/`)** | 1 | 1,598 | 1,582 | 222 | 35 | **416** |
| **TỔNG CỘNG TOÀN BỘ KIT** | **136** | **611,811** | **601,349** | **86,841** | **11,914** | **158,251** |

---

### 4.2. Top Các Tệp Tiêu Tốn Token Lớn Nhất (Top Token Consumers)

#### Top 15 Kỹ Năng (Skills):
| Tên Kỹ Năng | Số Tệp | Tổng Ký Tự | Số Dòng | Ước Tính Tokens | Tệp Tiêu Tốn Chính |
|---|:---:|:---:|:---:|:---:|---|
| `design-taste-frontend` | 2 | 92,795 | 1,267 | **24,420** | `references/full-guide.md` (88,335 chars / 23,246 tok) |
| `imagegen-frontend-mobile` | 2 | 44,646 | 1,515 | **11,749** | `references/full-guide.md` (41,751 chars / 10,987 tok) |
| `image-to-code` | 2 | 40,862 | 1,280 | **10,753** | `references/full-guide.md` (37,590 chars / 9,892 tok) |
| `imagegen-frontend-web` | 2 | 40,669 | 1,036 | **10,702** | `references/full-guide.md` (37,770 chars / 9,939 tok) |
| `stitch-design-taste` | 2 | 24,329 | 317 | **6,402** | `DESIGN.md` (12,183 chars) + `SKILL.md` (12,146 chars) |
| `brandkit` | 2 | 19,177 | 839 | **5,047** | `references/full-guide.md` (16,766 chars / 4,412 tok) |
| `redesign-existing-projects` | 1 | 15,210 | 179 | **4,003** | `SKILL.md` (15,210 chars) |
| `high-end-visual-design` | 1 | 10,941 | 106 | **2,879** | `SKILL.md` (10,941 chars) |
| `speckit.backend` | 1 | 10,662 | 169 | **2,806** | `SKILL.md` (10,662 chars) |
| `industrial-brutalist-ui` | 1 | 8,832 | 100 | **2,324** | `SKILL.md` (8,832 chars) |
| `managed-pentesting-with-strix` | 1 | 8,380 | 153 | **2,205** | `SKILL.md` (8,380 chars) |
| `minimalist-ui` | 1 | 8,261 | 93 | **2,174** | `SKILL.md` (8,261 chars) |
| `penetration-testing-with-strix` | 1 | 8,148 | 144 | **2,144** | `SKILL.md` (8,148 chars) |
| `gpt-taste` | 1 | 8,046 | 91 | **2,117** | `SKILL.md` (8,046 chars) |
| `ci-security-scanning-with-strix` | 1 | 7,988 | 137 | **2,102** | `SKILL.md` (7,988 chars) |

*Nhận định*: **Top 4 skills chiếm tới 57,624 tokens (36.4% toàn bộ kit)**. Nguyên nhân là do các tệp `references/full-guide.md` dạng monolith nguyên khối, thiếu cơ chế chia nhỏ (chunking) theo chủ đề.

#### Top 5 Quy Trình (Workflows):
1. `.agents/workflows/speckit.devops.md`: 3,545 chars (~933 tokens)
2. `.agents/workflows/speckit.gamedev.md`: 2,579 chars (~679 tokens)
3. `.agents/workflows/00-speckit.all.md`: 1,784 chars (~469 tokens)
4. `.agents/workflows/speckit.fix.md`: 1,682 chars (~443 tokens)
5. `.agents/workflows/07-speckit.implement.md`: 1,681 chars (~442 tokens)

---

### 4.3. Phân Tích Chi Phí Nạp Ngữ Cảnh Theo Từng IDE (Turn-0 Context Ingestion)

#### A. Môi Trường Antigravity (Gemini Engine) — Baseline Nặng Nề Nhất:
- **Tam trùng Rule Injection**: Generator tạo ra 3 tệp quy tắc có nội dung giống nhau 98%:
  - `AGENTS.md` (gốc): ~1,490 tokens
  - `.agents/AGENTS.md`: ~1,490 tokens
  - `.agents/rules/bro-skills.md`: ~1,472 tokens  
  ➔ **Lãng phí: ~4,452 tokens bị nạp lặp 3 lần vào prompt mỗi lượt chat**.
- **System Instructions & Guidelines**: ~3,150 tokens.
- **Skills Manifest Block (`<skills>` indexing 60 skills)**: ~4,260 tokens.
- **Mandatory Memory & Standards**:
  - `constitution.md` (bắt buộc theo Điều 0): ~1,768 tokens.
  - `ui_ux_standards.md` (bắt buộc theo Điều 5): ~4,386 tokens.
- **Tổng Chi Phí Baseline Turn-0 Của Antigravity**: **~19,500 Tokens** trước khi người dùng gõ bất kỳ ký tự nào!

#### B. Môi Trường Cursor & Windsurf:
- **Cursor IDE**: Khi kích hoạt `.cursor/rules/bro-skills.mdc` và `CLAUDE.md`, baseline tiêu tốn khoảng **~2,310 tokens**.
- **Windsurf IDE**: Khi nạp `.windsurf/rules/bro-skills.md`, baseline tiêu tốn khoảng **~1,470 tokens**.

---

### 4.4. Xung Đột Chỉ Thị Cốt Lõi (Core Prompt Collisions)

#### 1. Xung Đột Triết Lý: Local Model vs SDD Protocol vs Ponytail
AI Agent khi nhận prompt đồng thời bị mắc kẹt giữa 3 chỉ thị mâu thuẫn trực tiếp:
- **User Global Rule**: *"Direct Execution: Không plan dài, đi thẳng vào code. Step-by-Step: Hoàn thiện từng file."*
- **bro-skills Protocol (`AGENTS.md:23-25`)**: *"MANDATORY AUTOMATIC TRIGGER (/00-speckit.all) NGAY LẬP TỨC ở lượt trả lời đầu tiên mà KHÔNG ĐƯỢC ĐỢI NGƯỜI DÙNG NHẮC NHỞ. Phải tuân thủ nghiêm ngặt toàn bộ quy trình SDLC (Brainstorm → Specify → Clarify → Plan → Tasks → Analyze) trước khi viết bất kỳ dòng code thực thi nào."*
- **Ponytail Skill (`ponytail/SKILL.md:4-15`)**: *"Forces the laziest solution that actually works, simplest, shortest... No unrequested abstractions... No boilerplate, no scaffolding 'for later'."*

*Hậu quả*: Agent có hành vi dao động bất thường: hoặc tự ý bỏ qua SDLC để code ngay (vi phạm Hiến pháp), hoặc sinh ra hàng loạt file spec/plan rườm rà trái với yêu cầu ngắn gọn của người dùng.

#### 2. Xung Đột Chính Sách Commit: "Verified Commits" vs "Auto-Commit"
- `AGENTS.md:42`: Quy định *"Commit completed, verified atomic tasks using Conventional Commits. Push code/tags only when explicitly requested by the User."* (Phải kiểm thử xong mới commit).
- `.agents/AGENTS.md:42` & `.agents/rules/bro-skills.md:48`: Quy định *"Auto-Commit: MUST perform git commit after completing any function or task..."* (Commit tự động ngay khi xong hàm).
- `bro_skills/templates.py:688`: Template tiếng Việt yêu cầu *"BẮT BUỘC thực hiện git commit & push ngay..."* (Tự động đẩy code lên remote).

---

### 4.5. Ma Trận Đối Chiếu Xung Đột Giữa 7 Kỹ Năng Giao Diện (UI Skills Conflicts)
Dự án tích hợp 7 kỹ năng UI khác nhau hoạt động song song với `.agents/knowledge_base/ui_ux_standards.md`, dẫn đến các quy định đá nhau chan chát:

| Tiêu Chí Thiết Kế | `ui_ux_standards.md` | `stitch-design-taste` | `gpt-taste` | `high-end-visual-design` | `industrial-brutalist-ui` |
|:---|:---|:---|:---|:---|:---|
| **Căn giữa Hero (Hero Centering)** | Line 86: CẤM căn giữa nhàm chán | Lines 60, 74: CẤM Hero layout căn giữa | Line 48: **Ưu tiên căn giữa hoàn hảo (Cinematic Center)** ❌ | Line 25: Cấm bố cục 3 cột đối xứng | N/A |
| **Nút bấm Hero (CTAs)** | Nút bấm tiêu chuẩn | Line 61: Tối đa 1 CTA chính, cấm link phụ | Line 48: **Bắt buộc chính xác 2 CTA độ tương phản cao** ❌ | Line 54: Nút dạng viên thuốc (Pill) | N/A |
| **Chồng lấn phần tử (Overlapping)** | N/A | Lines 58, 73: **CẤM chồng lấn**, chữ không bao giờ đè ảnh | Line 49: **Ảnh nghệ thuật bay lơ lửng đè lên chữ từ góc phải** ❌ | Line 39: Các thẻ xếp chồng lên nhau | N/A |
| **Font chữ Inter** | Line 49: CẤM Inter làm font mặc định | Line 50: CẤM Inter cho creative/premium | Line 28: TUYỆT ĐỐI KHÔNG DÙNG Inter | Line 22: Liệt Inter vào danh sách CẤM | Line 35: **Khuyên dùng Inter Extra Bold làm font tối ưu** ❌ |
| **Font Serif** | Line 50: CẤM Serif làm font mặc định | Line 51: CẤM Garamond, Times New Roman | N/A | N/A | Line 53: **Khuyên dùng Playfair Display, Times New Roman** ❌ |
| **Eyebrow Tags (Nhãn phụ)** | Line 87: Giới hạn tối đa 1 eyebrow / 3 section | N/A | Line 52: **CẤM dùng pill-tags dưới Hero** | Line 59: **Bắt buộc gắn pill-badge siêu nhỏ trước H1/H2** ❌ | N/A |
| **Padding của CTA** | Line 91: `py-2 px-4` (8px dọc, 16px ngang) | Line 87: Tối thiểu 44px tap target | N/A | Line 54: **Padding cực rộng `px-6 py-3`** (gấp đôi) ❌ | N/A |
| **Giá trị Tailwind tùy biến (Arbitrary)** | Line 75: **CẤM dùng pixel cố định (`p-[18px]`, `text-[17px]`)** | Line 76: Dùng CSS Grid chuẩn | Line 41: Dùng Tailwind chuẩn | Lines 33, 51: **Dùng `opacity-[0.03]`, `rounded-[calc(...)]`** ❌ | Lines 37: Dùng clamp thô |

---

### 4.6. Lệch Pha Triết Lý An Ninh & Hiện Trạng Tài Liệu Dự Án

1. **Xung Đột Bảo Mật: Air-Gap Nội Bộ vs Cloud Exfiltration**:
   - `speckit.security/SKILL.md:14`: *"Never send private code or secrets to an external service."* (Tuyệt đối không gửi mã nguồn hay secret ra dịch vụ bên ngoài).
   - `penetration-testing-with-strix/SKILL.md:35`: *"If unsure... prefer Cloud — it avoids all local-infra friction. Cloud API runs on Strix's infrastructure via https://app.strix.ai/api/v1."* (Khuyên gửi toàn bộ code lên cloud Strix).
2. **Knowledge Base Mâu Thuẫn Với Thực Tế Hạ Tầng**:
   - `.agents/knowledge_base/infrastructure.md:9` ghi: `"- **Docker**: Not configured — need to set up Docker environment"`.
   - Thực tế: Dự án có sẵn `Dockerfile`, `docker-compose.yml`, `docker-compose.prod.yml`, và Hiến pháp quy định chính sách Docker-First bắt buộc!
3. **Các Tệp Khung Rỗng (Empty Skeletons)**:
   - `business_logic.md` và `data_schema.md` chỉ chứa các dòng ghi chú mẫu của scanner chưa được điền nội dung.

---

### 4.7. Danh Sách Workflows Đứt Gãy, Kỹ Năng Ảo & NTFS Junction Hỏng

1. **Workflows Rỗng Trỏ Vào Kỹ Năng Không Tồn Tại**:
   - `.agents/workflows/conductor-implement.md:7`: `1. Run @conductor-implement` (Skill không có thật).
   - `.agents/workflows/full-stack-orchestration-full-stack-feature.md:7`: `1. Run @full-stack-orchestration...` (Skill không có thật).
   - `.agents/workflows/speckit.3d.md:7`: `1. Run @speckit.3d` (Skill không có thật).
2. **Workflows Chứa Các Bước Tham Chiếu Hỏng**:
   - `.agents/workflows/speckit.gamedev.md`: Các dòng 13, 16, 20, 24, 29, 32, 38 gọi `@speckit.gamedev` (không tồn tại, chỉ có `speckit.game-embedded` và `speckit.game-native-js`); dòng 35 gọi `@speckit.3d`.
   - `.agents/workflows/speckit.orchestrate.md`: Gọi `@orchestrator`, `@speckit.gamedev`, `@speckit.ios` (đều không tồn tại dạng skill).
3. **Ghost Agents Trong Registry**:
   - `.agents/agents/registry.json`: Liệt kê 5 kỹ năng ảo không hề có trên đĩa: `speckit.ios`, `speckit.android`, `speckit.mobile`, `speckit.data`, `speckit.3d`.
4. **Windows NTFS Junction Bị Hỏng Nặng**:
   - Thư mục `.kiro/skills` là một Windows NTFS Junction trỏ tới `F:\wedabro\bro-skills\.agent\skills` (thư mục `.agent` số ít từ bản v1 cũ đã bị đổi tên thành `.agents/`).
   - Hậu quả: Khi truy cập, hệ thống ném lỗi `DirectoryNotFoundException` trên Windows và `ENOTDIR` bên trong Docker Linux (trùng khớp với sự cố `[LESSON-001]` trong `lessons_learned.md`).

---

## 5. TRỤ CỘT 4: AN TOÀN BẢO MẬT & TUÂN THỦ DEVOPS

### 5.1. Rà Soát Rò Rỉ Bí Mật (Secret Leakage Assessment)
- **Kiểm tra Git Tracking của `.env`**: Tệp `.env` tại thư mục gốc chỉ chứa thông tin cổng nội bộ (`NEXT_PUBLIC_PORT_FE=8900`, `ADMIN_PORT=8901`, `API_PORT=8902`). Lệnh `git ls-files .env` trả về rỗng. `.gitignore` (dòng 19) và `.dockerignore` (dòng 9) đã chặn theo dõi `.env`.
- **Quét Regex API Keys & Khóa Bí Mật**: Quét toàn bộ kho mã nguồn bằng các mẫu biểu thức chính quy cho Google API Key, GitHub Token, OpenAI API Key, AWS Access Key, RSA Private Key ➔ **Kết quả: Không phát hiện bất kỳ secret nào bị hardcode**.
- **An toàn Bộ Quét `ProjectScanner` (`scanner.py:503-507`)**: Bộ quét chỉ lấy danh sách tên biến môi trường (keys), loại bỏ hoàn toàn giá trị (values), ngăn chặn việc đẩy secret vào tài liệu Markdown.
- **Rủi ro lộ Token qua Exception URL (`notify_release.py:135, 154, 157`)**:
```python
135: bot_api_url = f"https://bot-api.zaloplatforms.com/bot{zalo_token}/sendMessage"
...
154: print(f"❌ Zalo Bot Platform HTTP Error {he.code}: {err_body}")
157: print(f"❌ Failed to send Zalo Bot Platform message: {e}")
```
Khi xảy ra lỗi kết nối mạng hoặc lỗi HTTP, chuỗi traceback của `urllib.error.HTTPError` chứa toàn bộ URL kèm `zalo_token`, dẫn đến nguy cơ in lộ token ra màn hình log công khai của GitHub Actions.

---

### 5.2. Phân Tích Chi Tiết Các Rủi Ro An Ninh Subprocess & Supply Chain

#### [SEC-05] (HIGH) Thực thi Native Binary từ Internet Không Kiểm Tra Hash SHA-256
- **Vị trí**: `npm/bro-skills.cjs`, dòng 82, 134, 141–152:
```javascript
82:  const client = currentUrl.startsWith("https") ? https : http;
...
134: const downloadUrl = `https://github.com/wedabro/bro-skills/releases/latest/download/${releaseAsset}`;
141: await downloadBinary(downloadUrl, binaryPath);
144: if (platform !== "win32") { fs.chmodSync(binaryPath, 0o755); }
148: const res = spawnSync(binaryPath, cliArgs, { cwd: process.cwd(), stdio: "inherit" });
```
- **Phân tích hiểm họa**:
  1. Khi người dùng chạy lệnh `npx bro-skills` trên máy không có sẵn Python, trình bao bọc Node.js tự động tải binary `.exe` hoặc ELF từ GitHub Releases, gán quyền thực thi và chạy ngay lập tức mà **hoàn toàn không xác thực mã băm SHA-256 hay chữ ký số**.
  2. Dòng 82 cho phép chuyển hướng âm thầm từ HTTPS sang giao thức không mã hóa HTTP.
  3. Nếu tài khoản GitHub bị chiếm quyền hoặc luồng mạng bị can thiệp (MITM/DNS Hijack), mã độc có thể được thực thi nguyên bản trên máy lập trình viên. Trong khi đó, module `_update_standalone` trong `cli.py` đã có kiểm tra SHA-256 nhưng tệp NPX runner lại bỏ qua chốt chặn này.

#### [SEC-04] (MEDIUM) Kích hoạt `shell=is_windows` trong Subprocess Run
- **Vị trí**: `bro_skills/cli.py`, dòng 1077, 1093, 1103, 1115:
```python
1077: is_windows = sys.platform.startswith('win')
...
1093: result = subprocess.run(cmd, check=True, text=True, shell=is_windows)
```
- **Phân tích hiểm họa**: Khi `shell=True` trên Windows, Python nối chuỗi đối số và chuyển qua `cmd.exe /c`. `cmd.exe` tự động tìm kiếm tệp thực thi trong thư mục hiện hành (Current Working Directory) trước danh sách đường dẫn hệ thống trong biến môi trường `PATH`. Kẻ tấn công có thể đặt sẵn file `npm.bat` hoặc `git.cmd` độc hại trong repo để chiếm quyền thực thi khi người dùng chạy lệnh update (Binary Planting Attack).

#### [SEC-06] (MEDIUM) Gọi PowerShell Khuyết Đường Dẫn Kèm Bỏ Qua Chính Sách
- **Vị trí**: `bro_skills/cli.py`, dòng 1022–1028:
```python
subprocess.Popen(
    [
        "powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass",
        "-File", str(updater), str(os.getpid()), str(staged), str(target), str(temp_dir),
    ],
    creationflags=creation_flags,
)
```
- **Phân tích hiểm họa**: Gọi `"powershell.exe"` dạng tương đối thay vì dùng đường dẫn tuyệt đối `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`, mở ra nguy cơ nạp binary giả mạo từ thư mục hiện hành trên các hệ thống Windows cấu hình lỏng lẻo.

#### [SEC-08] (MEDIUM) Lỗ Hổng Zip Slip (CWE-22) Trong Giải Nén Dự Phòng
- **Vị trí**: `bro_skills/cli.py:1150`, `install.sh:57`, `install.ps1:53`:
```python
with zipfile.ZipFile(io.BytesIO(data)) as zf:
    zf.extractall(tmp_dir)
```
- **Phân tích hiểm họa**: Hàm `extractall()` không kèm tham số `filter='data'` (chuẩn an toàn từ Python 3.12). Nếu tệp zip chứa các đường dẫn tương đối độc hại dạng `../../../../etc/cron`, tệp có thể ghi đè ra ngoài thư mục đích.

#### [SEC-12] (MEDIUM) Prompt Ép AI Tự Động Git Push
- **Vị trí**: `bro_skills/templates.py:688`:
```markdown
- **Tự động Commit**: BẮT BUỘC thực hiện git commit & push ngay sau khi hoàn thành bất kỳ tính năng hoặc tác vụ nào theo chuẩn Conventional Commits.
```
- **Phân tích hiểm họa**: Trái với Hiến pháp dự án. Hành vi tự động push mã nguồn sau mỗi tác vụ mà không có sự kiểm duyệt của con người có thể làm rò rỉ mã lỗi hoặc bí mật vô tình sinh ra lên server công khai.

---

### 5.3. Tuân Thủ Môi Trường Docker Runtime & Hạ Tầng Container
- **Tuân thủ Non-Root User**: `Dockerfile` định nghĩa `RUN useradd --create-home --uid 10001 appuser` và chạy với `USER appuser`. Container không chạy bằng `root`, hạn chế tối đa nguy cơ container breakout.
- **Vấn đề Quyền Sở Hữu Tệp (File Ownership Mismatch)**: Các chỉ thị `COPY` tệp mã nguồn và templates vào container thực hiện trước dòng `USER appuser` mà không có cờ `--chown=appuser:appuser`. Kết quả là toàn bộ thư mục `/app` thuộc quyền `root:root`, ép người dùng phải dùng cờ `-p no:cacheprovider` để tránh lỗi quyền ghi.
- **Thiếu Cấu Hình Volume Cho Môi Trường Phát Triển**: Tệp `docker-compose.yml` không định nghĩa khối `volumes:`. Lập trình viên khi sửa mã nguồn trên máy host buộc phải chạy `docker compose build` lại image thì thay đổi mới có hiệu lực trong test runner.

---

## 6. THANG ĐO ĐIỂM SỐ ĐỊNH LƯỢNG (SCORECARD BREAKDOWN)

Thang điểm được tính toán dựa trên 5 trụ cột thành phần theo trọng số đồng đều 20% mỗi trụ cột:

$$\text{Overall Score} = \sum_{i=1}^{5} (\text{Pillar Score}_i \times 0.20)$$

| # | Trụ Cột Đánh Giá (Audit Pillar) | Trọng Số | Điểm Số | Xếp Hạng | Căn Cứ & Luận Điểm Đánh Giá Chính |
|---|---|:---:|:---:|:---:|---|
| **P1** | **Architecture & Modularity** | 20% | **71 / 100** | Khá (B) | **Ưu điểm**: Zero runtime dependency, 24 skill aliases, 3-way diff engine, sao lưu tự động.<br>**Khuyết điểm**: Dual-source of truth (5,500 dòng Markdown nhúng trong Python), God module `cli.py`, bug NameError `_numeric_fallback`, dead code `is_legacy = True`. |
| **P2** | **Code Quality & Maintainability** | 20% | **61 / 100** | Trung bình - Khá (C+) | **Ưu điểm**: Phân tách module rõ chức năng, cấu hình packaging PEP 621 chuẩn.<br>**Khuyết điểm**: Type hints chỉ đạt 9.0%, 0 custom exception, 33 generic excepts, 1 bare except, nuốt ngoại lệ âm thầm, 5 file monolith chiếm 73% code. |
| **P3** | **Test Coverage & Reliability** | 20% | **82 / 100** | Tốt (B+) | **Ưu điểm**: 91/91 test cases pass 100% trong Docker container trong 3.69s; các module phụ trợ đạt độ phủ 88% - 100%.<br>**Khuyết điểm**: Tổng độ phủ 68.4%, module điều phối `cli.py` chỉ đạt 23.5%, thiếu test cho các lệnh CLI cốt lõi. |
| **P4** | **AI Prompt & Token Efficiency** | 20% | **48 / 100** | Kém (D) | **Ưu điểm**: Danh mục kỹ năng phong phú (60 skills, 45 workflows).<br>**Khuyết điểm**: Tổng kit phình to 611 KB (~158K tokens); tam trùng rules lãng phí 4.4K tokens/turn; baseline Antigravity ~19.5K tokens; mâu thuẫn 7 UI skills; 3 workflows rỗng; junction NTFS hỏng. |
| **P5** | **Security & DevOps Hardening** | 20% | **78 / 100** | Khá (B) | **Ưu điểm**: Docker chạy non-root (UID 10001); không có hardcoded secret; scanner loại bỏ values; CI/CD có SHA-256 checksum.<br>**Khuyết điểm**: NPX runner chạy binary không kiểm tra hash (SEC-05); `shell=is_windows` (SEC-04); rủi ro Zip Slip; template ép git push tự động. |
| **Σ** | **OVERALL PRODUCTION-READINESS** | **100%** | **68.0 / 100** | **Khá (C+)** | **Đạt chuẩn vận hành thực tế nhưng bắt buộc hoàn thành lộ trình khắc phục P0 trước khi triển khai rộng rãi.** |

### Chi Tiết Công Thức Tính:
$$\text{Overall Score} = (71 \times 0.20) + (61 \times 0.20) + (82 \times 0.20) + (48 \times 0.20) + (78 \times 0.20)$$
$$\text{Overall Score} = 14.2 + 12.2 + 16.4 + 9.6 + 15.6 = \mathbf{68.0 / 100}$$

---

## 7. MA TRẬN RỦI RO TOÀN DIỆN (COMPREHENSIVE RISK MATRIX)

| Mã ID | Vấn Đề / Lỗ Hổng Kỹ Thuật | Vị Trí (File & Line) | Phân Loại | Mức Nghiêm Trọng | Xác Suất | Mức Rủi Ro Tổng Hợp |
|---|---|---|---|:---:|:---:|:---:|
| **BUG-01** | Gọi hàm không tồn tại `_numeric_fallback()` gây NameError crash trên Linux/Unix | `bro_skills/cli.py:219` | Architecture / CLI | **High** | Cao (trên Unix) | **HIGH** |
| **SEC-05** | Tải và thực thi native binary từ GitHub Releases không kiểm tra hash SHA-256 trong NPX Runner | `npm/bro-skills.cjs:141-152` | Security / Supply Chain | **High** | Thấp | **HIGH** |
| **TOK-01** | Tam trùng file rules (`AGENTS.md`, `.agents/AGENTS.md`, `bro-skills.md`) lãng phí ~4.4K tokens mỗi turn | `generator.py:301-308, 438-441` | AI Prompt / Token | **Medium** | Rất cao | **HIGH** |
| **BUG-02** | Gán cứng `report["is_legacy"] = True` biến nhánh cấu trúc đạt chuẩn thành Dead Code | `bro_skills/cli.py:798` | Architecture / Logic | **Medium** | Tuyệt đối (100%) | **MEDIUM** |
| **SEC-04** | Dùng `shell=is_windows` trong `subprocess.run` mở ra bề mặt tấn công Binary Planting | `bro_skills/cli.py:1093, 1103, 1115` | Security / Process | **Medium** | Trung bình | **MEDIUM** |
| **SEC-06** | Gọi `powershell.exe -ExecutionPolicy Bypass` dạng tương đối không định danh đường dẫn | `bro_skills/cli.py:1022-1028` | Security / Windows | **Medium** | Thấp | **MEDIUM** |
| **SEC-08** | Lỗ hổng Zip Slip tiềm ẩn khi giải nén bằng `extractall()` không kèm bộ lọc đường dẫn | `bro_skills/cli.py:1150`, `install.sh:57` | Security / File I/O | **Medium** | Thấp | **MEDIUM** |
| **SEC-12** | Prompt template tiếng Việt ép AI tự động `git push` mã nguồn sau mỗi tác vụ | `bro_skills/templates.py:688` | Security / Prompting | **Medium** | Cao | **MEDIUM** |
| **TOK-02** | Xung đột chỉ thị cốt lõi: Direct Execution vs SDD /00-speckit.all vs Ponytail | Global Rule vs `AGENTS.md:23` | AI Governance | **Medium** | Rất cao | **MEDIUM** |
| **TOK-03** | Mâu thuẫn trực tiếp giữa 7 UI Skills về Hero centering, CTAs, Bento, Inter font | `skills/*/SKILL.md` vs `ui_ux.md` | AI Prompting | **Medium** | Cao | **MEDIUM** |
| **TOK-04** | 3 Workflows rỗng trỏ vào skill ảo (`conductor-implement`, `full-stack`, `speckit.3d`) | `.agents/workflows/*.md` | AI Workflows | **Medium** | Cao | **MEDIUM** |
| **TOK-05** | NTFS Junction `.kiro/skills` bị đứt gãy trỏ tới thư mục `.agent` cũ | `.kiro/skills` | Architecture / Windows | **Medium** | Tuyệt đối (100%) | **MEDIUM** |
| **BUG-03** | Lệnh `bro-skills validate` thiếu `sys.exit(1)` khi kiểm tra thất bại | `bro_skills/cli.py:864` | QA / CI Gate | **Medium** | Trung bình | **MEDIUM** |
| **QA-01** | Mô-đun điều phối `cli.py` trũng kiểm thử nghiêm trọng (độ phủ chỉ đạt 23.5%) | `bro_skills/cli.py` | QA / Testing | **Medium** | Cao | **MEDIUM** |
| **SEC-01** | Nguy cơ in lộ `ZALO_BOT_TOKEN` qua exception URL trong log CI/CD | `notify_release.py:135, 157` | Security / Secrets | **Medium** | Thấp | **MEDIUM** |
| **ARCH-01**| Anti-pattern Dual-Source: 5,500 dòng Markdown nhúng trong Python | `*_templates.py` | Architecture / Maintain | **Medium** | Rất cao | **MEDIUM** |
| **BUG-04** | Thiếu tham số `attrs` khi gọi `get_workflows_for_project_type` trong validator | `bro_skills/validators.py:52` | Architecture / Logic | **Low** | Trung bình | **LOW** |
| **SEC-13** | Lệnh `uninstall` xóa trắng tệp cấu hình riêng của người dùng trong `.kiro/` và `.continue/` | `bro_skills/cli.py:1222, 1227` | Data Safety | **Low** | Thấp | **LOW** |
| **DEV-01** | Quyền sở hữu file `/app` thuộc `root:root` gây cảnh báo quyền ghi cache pytest | `Dockerfile:10-19` | DevOps / Docker | **Low** | Tuyệt đối (100%) | **LOW** |
| **DEV-02** | `docker-compose.yml` thiếu bind volume phục vụ lập trình và kiểm thử nóng | `docker-compose.yml` | DevOps / Tooling | **Low** | Cao | **LOW** |
| **QA-02** | Bare `except:` vi phạm PEP8 và 33 khối generic `except Exception:` nuốt lỗi | `generator.py:854`, `scanner.py:73` | Code Quality | **Low** | Cao | **LOW** |

---

## 8. LỘ TRÌNH HÀNH ĐỘNG KHẮC PHỤC (ACTIONABLE REMEDIATION ROADMAP)

### Giai Đoạn P0: Hotfix Khẩn Cấp (Phát hành ngay trong bản v1.13.1)
*Mục tiêu: Triệt tiêu các lỗi crash runtime, lỗi bảo mật tải binary và khôi phục tính toàn vẹn của các workflows.*

1. **Vá lỗi NameError trong CLI (`bro_skills/cli.py:219`)**:
   - Thay thế `return _numeric_fallback()` bằng lệnh gọi khối xử lý số có sẵn trong `select_menu` hoặc định nghĩa hàm fallback chuẩn.
2. **Khắc phục Dead Code trong Audit (`bro_skills/cli.py:798`)**:
   - Gỡ bỏ dòng gán cứng `report["is_legacy"] = True` tại dòng 798 để nhánh cấu trúc đạt chuẩn có thể hiển thị bình thường.
3. **Thêm xác thực mã băm SHA-256 trong NPX Runner (`npm/bro-skills.cjs`)**:
   - Tải tệp `.sha256` đi kèm từ GitHub Releases, dùng `crypto.createHash('sha256')` đối chiếu tính toàn vẹn của binary trước khi chạy. Từ chối tải qua giao thức `http://`.
4. **Đồng bộ quy định Commit trong Template (`bro_skills/templates.py:688`)**:
   - Xóa bỏ cụm từ `& push`, đưa về quy tắc: chỉ commit cục bộ khi hoàn thành task đã kiểm thử, chỉ push khi có lệnh từ người dùng.
5. **Khắc phục Workflows rỗng & Đứt gãy Liên kết**:
   - Sửa `conductor-implement.md` và `full-stack-orchestration...md` trỏ về `@speckit.implement`.
   - Sửa các bước trong `speckit.gamedev.md` trỏ về `@speckit.game-native-js` hoặc `@speckit.game-embedded`.
   - Xóa bỏ hoặc tạo mới kỹ năng cho `speckit.3d`.
6. **Sửa Windows NTFS Junction hỏng**:
   - Tạo lại liên kết `.kiro/skills` trỏ chính xác vào `.agents/skills` (hoặc loại bỏ junction nếu không dùng Kiro).
7. **Thêm Exit Code cho `cmd_validate` (`bro_skills/cli.py:864`)**:
   - Bổ sung `sys.exit(1)` khi phát hiện kiểm tra thất bại để bảo vệ cổng CI/CD.

---

### Giai Đoạn P1: Nâng Cấp Kiến Trúc & Tối Ưu Hóa Token (Phiên bản v1.14.0)
*Mục tiêu: Cắt giảm lãng phí ngữ cảnh AI, xử lý dứt điểm rủi ro subprocess và thống nhất cấu trúc dữ liệu.*

1. **Hợp Nhất Tam Trùng Rules Cho Antigravity**:
   - Trong `generator.py`: Chỉ duy trì 1 file quy tắc chuẩn tại `.agents/rules/bro-skills.md` hoặc cấu hình tệp trỏ nhẹ (pointer) từ `AGENTS.md`, cắt giảm ngay lập tức **~3,000 tokens mỗi turn**.
2. **Loại Bỏ `shell=is_windows` Trong `cli.py`**:
   - Dùng `shutil.which()` để định danh tệp thực thi (`npm.cmd`, `pipx.exe`) và gọi `subprocess.run(..., shell=False)`.
3. **Chuyển Đổi Kho 5,500 Dòng Templates Sang Tài Nguyên Package**:
   - Đưa toàn bộ các file `.md` vào thư mục `bro_skills/assets/`, sử dụng `importlib.resources.files()` để nạp template khi cài đặt, xóa sổ hoàn toàn anti-pattern Dual-source.
4. **Chia Nhỏ Các Tài Liệu Tham Khảo Khổng Lồ**:
   - Tách tệp `references/full-guide.md` (88 KB / 23K tokens) của `design-taste-frontend` và các tệp imagegen thành các chủ đề nhỏ (`typography.md`, `layout.md`, `animation.md`), nạp có chọn lọc qua grep.
5. **Cập Nhật Thực Tế Hạ Tầng Trong Knowledge Base**:
   - Sửa `infrastructure.md` ghi nhận đúng cấu hình Docker hiện có, điền nội dung thực tế hoặc gỡ bỏ các file template rỗng.

---

### Giai Đoạn P2: Chuẩn Hóa Ngoại Lệ & Mở Rộng Độ Phủ QA (Phiên bản v1.15.0)
*Mục tiêu: Đưa chất lượng mã nguồn lên chuẩn thư viện công nghiệp và đạt độ phủ kiểm thử >85%.*

1. **Xây Dựng Cây Ngoại Lệ Chuẩn (`bro_skills/exceptions.py`)**:
   - Định nghĩa `BroSkillsError`, `ScannerError`, `ScaffoldingError`, `ValidationError`.
   - Thay thế toàn bộ 33 khối generic `except Exception:` và 1 bare `except:`, không nuốt lỗi âm thầm.
2. **Viết Bộ Test Tích Hợp Cho Toàn Bộ Lệnh CLI (`tests/test_cli_commands.py`)**:
   - Bổ sung unit và integration tests cho: `cmd_init`, `cmd_install`, `cmd_list_skills`, `cmd_list_workflows`, `cmd_validate`, `cmd_status`.
   - Nâng độ phủ của `cli.py` từ **23.5% lên >75%**, nâng độ phủ toàn codebase lên **>85%**.
3. **Bổ Sung Test Case Cho Terminal Unix/Linux**:
   - Thêm test giả lập môi trường terminal Unix (`tty`, `termios`) trong `test_cli_menu.py` mà không ép mock Windows.
4. **Bổ Sung Type Annotations**:
   - Trang bị type hints hoàn chỉnh cho `generator.py`, `scanner.py` và `cli.py`. Tích hợp `mypy` vào quy trình CI.
5. **Hòa Giải Xung Đột Prompting**:
   - Thiết lập thứ tự ưu tiên rõ ràng: khi nào áp dụng Direct Execution (sửa lỗi nhỏ, script đơn) và khi nào bắt buộc chạy quy trình SDLC `/00-speckit.all` (tính năng mới, module lớn).

---

### Giai Đoạn P3: Tối Ưu Hóa DevOps & Bảo Trì Dài Hạn (Phiên bản v2.0.0)
1. **Hoàn Thiện Cấu Hình Docker Container**:
   - Thêm `--chown=appuser:appuser` vào các lệnh `COPY` trong `Dockerfile`.
   - Bổ sung khối mount volume cho môi trường dev trong `docker-compose.yml`.
2. **An Toàn Khóa Lưu Trữ (Zip Slip Hardening)**:
   - Thêm bộ lọc `filter='data'` khi gọi `extractall()` trên Python 3.12+ hoặc kiểm tra `os.path.commonpath`.
3. **Bảo Vệ Token Trong CI/CD**:
   - Triệt tiêu token trong URL lỗi tại `notify_release.py` trước khi in ra log.
4. **Tinh Gọn Danh Mục Kỹ Năng Giao Diện**:
   - Nhóm 7 kỹ năng UI hiện tại thành 1 kỹ năng cốt lõi `speckit.uiux` kèm các bộ preset phong cách (Brutalist, Minimalist, Luxury, Bento) có thể chọn lọc linh hoạt, giải quyết dứt điểm mâu thuẫn chỉ thị.

---

## 9. PHƯƠNG PHÁP XÁC MINH ĐỘC LẬP (INDEPENDENT VERIFICATION GUIDE)

Bất kỳ kiểm toán viên hoặc kỹ sư độc lập nào cũng có thể tái thẩm định toàn bộ các kết luận trong báo cáo này thông qua các lệnh thực thi dưới đây:

### 9.1. Xác Minh Test Suite & Docker Runtime
Chạy bộ test suite chính thức trong Docker container:
```powershell
docker compose run --rm test
```
*Kỳ vọng*: 91 passed in ~3-4s (100% pass rate).

Chạy kiểm tra verbose để xác nhận cảnh báo quyền sở hữu cache:
```powershell
docker compose run --rm test pytest -v
```
*Kỳ vọng*: Xuất hiện cảnh báo `PytestCacheWarning: [Errno 13] Permission denied: '/app/pytest-cache-files-...'`.

### 9.2. Xác Minh Lỗi NameError `_numeric_fallback` Trong CLI
Chạy kiểm tra sự tồn tại của hàm định nghĩa trong gói:
```powershell
docker compose run --rm test python -c "
with open('bro_skills/cli.py') as f:
    for i, line in enumerate(f, 1):
        if '_numeric_fallback' in line:
            print(f'Line {i}: {line.strip()}')
"
```
*Kỳ vọng*: Chỉ tìm thấy 1 dòng gọi duy nhất tại dòng 219 (`return _numeric_fallback()`), hoàn toàn không có `def _numeric_fallback`.

### 9.3. Xác Minh Dead Code Gán Cứng `is_legacy = True`
```powershell
docker compose run --rm test python -c "
with open('bro_skills/cli.py') as f:
    lines = f.readlines()
for idx in range(796, 802):
    print(f'Line {idx+1}: {lines[idx].strip()}')
"
```
*Kỳ vọng*: Dòng 798 in ra `report[\"is_legacy\"] = True` nằm trơ trọi ngoài mọi khối điều kiện.

### 9.4. Xác Minh Tỷ Lệ Statement Coverage Thực Tế
Chạy script đo coverage qua module `trace` chuẩn:
```powershell
docker compose run --rm test python -c "
import trace, pytest, sys, glob, os, ast
tracer = trace.Trace(count=1, trace=0, ignoredirs=[sys.prefix, sys.exec_prefix])
tracer.runfunc(pytest.main, ['-q', '-p', 'no:cacheprovider'])
r = tracer.results()
tot_exec, tot_cov = 0, 0
for f in sorted(glob.glob('bro_skills/**/*.py', recursive=True)):
    abs_f = os.path.abspath(f)
    cov = sum(1 for (fn, lno), c in r.counts.items() if os.path.abspath(fn) == abs_f)
    with open(f, 'r', encoding='utf-8') as fp:
        tree = ast.parse(fp.read(), filename=f)
    exec_lines = {n.lineno for n in ast.walk(tree) if hasattr(n, 'lineno') and isinstance(n, (ast.stmt, ast.expr))}
    tot_exec += len(exec_lines)
    tot_cov += cov
    print(f'{f:<35}: {len(exec_lines):>4} stmts, {cov:>4} covered ({cov/len(exec_lines)*100:5.1f}%)')
print(f'TOTAL: {tot_exec} stmts, {tot_cov} covered ({tot_cov/tot_exec*100:5.1f}%)')
"
```
*Kỳ vọng*: Tổng số statements khoảng 4,463; covered khoảng 3,054 câu lệnh (tỷ lệ xấp xỉ **68.4%**); `cli.py` đạt xấp xỉ **23.5%**.

### 9.5. Xác Minh Tam Trùng Rules & Sai Khác Cam Kết Commit
```powershell
Get-FileHash "AGENTS.md", ".agents/AGENTS.md", ".agents/rules/bro-skills.md"
Compare-Object (Get-Content "AGENTS.md") (Get-Content ".agents/AGENTS.md")
```

### 9.6. Xác Minh Lỗ Hổng Không Check Hash Trong NPX Runner
```powershell
Get-Content npm/bro-skills.cjs | Select-String -Pattern "spawnSync\(binaryPath" -Context 5
```
*Kỳ vọng*: Thấy trực tiếp lệnh `spawnSync` chạy `binaryPath` ngay sau khi tải mà không có khối `crypto.createHash` nào.

### 9.7. Xác Minh NTFS Junction Bị Hỏng (.kiro/skills)
```powershell
Get-Item ".kiro/skills" | Select-Object Name, LinkType, Target
```
*Kỳ vọng*: Target trỏ vào `F:\wedabro\bro-skills\.agent\skills`, trả về `Test-Path = False`.

---

**Kết thúc Báo Cáo Kiểm Định Toàn Diện bro-skills v1.13.0**  
*Biên soạn bởi Master Report Compiler Worker (`.agents/worker_report_r5`)*  
*Căn cứ trên dữ liệu điều tra thực nghiệm độc lập từ 4 phân ban: Architecture (R1), QA (R2), AI Skills (R3), Security & DevOps (R4).*
