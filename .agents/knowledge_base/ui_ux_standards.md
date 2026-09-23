# 🎨 UI/UX Standards (Anti-Slop & Premium)

## 🚫 Zero-Annotation & Self-Explanatory UI (Quy Tắc Tuyệt Đối Không Thêm Chú Thích)
- **Tuyệt Đối Không Thêm Chú Thích**: Trên toàn bộ website của dự án này, **TUYỆT ĐỐI KHÔNG thêm các khối chú thích, thanh chú giải (legend), ghi chú màu sắc, dòng diễn giải dài dòng hay hint text thừa thãi** dưới các card, biểu đồ, bảng hay sơ đồ.
- **Tối Giản & Trực Quan (Self-Explanatory)**: Giao diện phải tự giải thích thông qua tên nút bấm, icon rõ ràng và luồng thao tác thực tế. Dành trọn vẹn diện tích màn hình cho dữ liệu nghiệp vụ chính và các nút hành động trực tiếp.
- **Biểu Đồ Clean & Focused**: Tất cả biểu đồ (Chart.js, Recharts, SVG, Canvas, v.v.) BẮT BUỘC tắt thanh chú giải (`legend: { display: false }`). Dữ liệu được thể hiện trực quan qua trục tọa độ, đường xu hướng hoặc tooltip hover khi tương tác, không chiếm dụng không gian hiển thị bằng thanh legend tĩnh.
- **Không Ghi Chú Hint Thừa**: Không đặt các đoạn văn bản hướng dẫn hiển nhiên kiểu "Ghi chú: màu đỏ thể hiện..., màu xanh thể hiện...". Màu sắc và trạng thái UI phải tuân theo chuẩn ngữ nghĩa tự nhiên (Semantic: Đỏ = Lỗi/Cảnh báo, Xanh = Tốt, Vàng = Chú ý).

## 🌈 Brand Palette & Color Calibration (Chống Chói Mắt & Êm Dịu Thị Giác)
- **Anti-Glare Canvas (Quy Tắc Chống Chói Nền Toàn Màn Hình)**:
  - **TUYỆT ĐỐI CẤM dùng màu trắng tinh 100% (`#FFFFFF`) làm nền toàn trang (Body / Full-Page Canvas)**. Nền trắng tinh khiết trên màn hình LED/OLED phát quang cực đại đập thẳng vào mắt, gây chói lóa, co thắt đồng tử và nhức mỏi mắt chỉ sau 15-20 phút làm việc.
  - Toàn bộ nền trang (Body / App Shell) BẮT BUỘC dùng màu nền **Off-White / Warm Bone / Muted Neutral** dịu mắt (ví dụ: `#F8F9FA`, `#F9F9F8`, `#F5F6F8`, `#FBFBFA`, `#FAFAFA`).
  - Nền trắng tinh `#FFFFFF` **chỉ được dùng cho bề mặt các thẻ (Cards), bảng điều khiển (Panels), hoặc Modal nổi lên trên nền Canvas**, tạo độ sâu và phân tầng thị giác êm ái mà không bị lóa mắt.
- **Eye-Friendly Contrast (Tương Phản Êm Dịu Bảo Vệ Mắt: Tỷ Lệ 7:1 – 12:1)**:
  - **TUYỆT ĐỐI CẤM dùng chữ đen tuyền 100% (`#000000`) trên nền trắng**: Chữ đen tuyệt đối tạo độ tương phản quá gắt (21:1), gây ra hiệu ứng quầng sáng (Halation) làm mỏi cơ mắt khi đọc lâu.
  - Văn bản chính (Body Text & Headings) BẮT BUỘC dùng tông **Deep Charcoal / Off-Black / Slate** mềm mại (ví dụ: `#1E293B`, `#111827`, `#2B2D42`, `#0F172A`).
  - Văn bản phụ (Secondary / Muted Text): Dùng xám trung tính mềm (`#64748B`, `#6B7280`), đảm bảo tỷ lệ tương phản đạt chuẩn WCAG AA/AAA ($\ge 4.5:1$) mà mắt nhìn dễ chịu liên tục hàng giờ.
- **Saturation Cap $\le 75\%$ & Không Dùng Màu Neon**:
  - TUYỆT ĐỐI KHÔNG dùng các gam màu neon chói lọi (Electric Lime, Hot Pink, Cyberpunk Yellow, Pure Cyan) trên các nút bấm lớn hoặc diện tích rộng.
  - Màu nhấn (Accent Color) phải được giảm độ bão hòa (Desaturated / Muted, Saturation $\le 75\%$) để võng mạc không bị kích thích quá độ.
- **1 Accent Rule & Tỷ Lệ 60-30-10**:
  - Chọn duy nhất 1 màu nhấn (1 Accent Rule) xuyên suốt toàn bộ website.
  - Áp dụng nghiêm ngặt tỷ lệ phân bổ thị giác: **60% Nền dịu mắt (Canvas Neutral)** - **30% Bề mặt cấu trúc (Cards/Containers)** - **10% Điểm nhấn tương tác (Primary CTA/Active Elements)**.
- **Soft Dark Mode (Giao Diện Tối Êm Dịu - Không Đen Tuyền)**:
  - Khi hỗ trợ giao diện tối (Dark Mode), **TUYỆT ĐỐI CẤM dùng nền đen tuyền `#000000`**. Phải dùng tông xám than chì sâu / Slate ấm (`#090D16`, `#0F172A`, `#18181B`).
  - Chữ trong Dark Mode không dùng `#FFFFFF` chói mắt mà dùng **Soft White / Off-White** (`#F1F5F9`, `#E2E8F0`, `#CBD5E1`) để triệt tiêu hiện tượng lóa mắt ban đêm và bóng ma (OLED smearing).
- **Anti-Default & Palette Tự Nhiên**:
  - CẤM dùng màu mặc định trình duyệt (pure red `#FF0000`, pure green `#00FF00`, pure blue `#0000FF`). CẤM lạm dụng gradient tím xanh "AI Purple glow".
  - Tránh các bảng màu vàng đất/be rẻ tiền của AI trừ khi có yêu cầu riêng. Ưu tiên các bảng màu tự nhiên, sang trọng và dịu mắt như: Cold Luxury (silver-grey + chrome), Forest (deep green + bone), Slate & Navy, hoặc Warm Charcoal & Off-White.


## 🧭 Systemic Layout & Ownership
- **Shared Page Shell**: Manage the header, sidebar, footer, content container,
  breadcrumbs, page title, and page actions through shared layout components.
  Do not rebuild the shell inside individual pages.
- **Strict Main Layout Protection (Khóa Cứng Layout Chính)**: Shared Page Shell (Header, Sidebar, Footer, Main Container) là layout chuẩn cố định toàn website. TUYỆT ĐỐI KHÔNG tự ý chỉnh sửa hay làm biến dạng Layout chính khi code các trang con. Hạn chế tối đa việc sửa Layout chính. Trong trường hợp đặc biệt cần điều chỉnh Layout chính, BẮT BUỘC PHẢI HỎI VÀ NHẬN ĐƯỢC XÁC NHẬN CỦA USER trước khi sửa.
- **Page-Family Consistency**: Pages with the same purpose must share the same
  content width, horizontal padding, title position, and composition pattern.
- **Single Change Point**: Centralize color, typography, spacing, radius, shadow,
  container width, breakpoints, control height, z-index, and motion in design
  tokens, CSS variables, theme configuration, or typed component variants.
- **Shared Primitives**: Standardize buttons, fields, cards, tables, dialogs,
  drawers, loading states, empty states, and error states. Feature code composes
  these primitives instead of restyling them.


## 🔡 Typography & Font-Size Guidelines (Anti-Slop)
- **Unit Standard**: Always use `rem` units (calculated from browser default root font-size, usually 16px) for scalability.
- **Display Font**: FORBIDDEN to use `Inter` as default for creative headings. Use `Geist`, `Satoshi`, `Cabinet Grotesk`, `Outfit`, or a project-specific font.
- **Serif Discipline**: DO NOT use Serif fonts as default unless brand requires editorial/luxury/vintage styles. Forbidden to mix serif and sans-serif fonts in the same heading.
- **Default/Body Text Size**:
  - **Interactive-Heavy Pages (Interactive/Dashboards/Forms)**: Main body text size should be 14px to 20px (0.875rem - 1.25rem). Prefer 1rem (16px) as the default to optimize information density, button spacing, text inputs, and controls.
  - **Text-Heavy Pages (Content-rich/Articles/Blogs)**: Main body text size should be 18px to 24px (1.125rem - 1.5rem) to ensure readability for long paragraphs. NEVER exceed 24px for body text.
- **Secondary/Sub-text**: Should be roughly 2 font sizes smaller than the body font (e.g., 0.875rem / 14px when Body is 16px; or 0.8125rem - 0.85rem / 13px when Body is 18px) for caption, metadata, and description.
- **Optimal Line Length (Measure)**: For body blocks (especially text-heavy layouts), constrain the text container width so that each line contains **50 to 75 characters** (including spaces). (Under 50 characters causes rapid eye movements; over 75 characters makes it hard to locate the next line).
- **Headings Hierarchy**:
  - **Desktop H1 Size**: Experiment with sizes between 30px and 50px (1.875rem - 3.125rem). H1 headings max 2 lines. Subtext max 20 words.
  - **Font Weight**: Use solid, prominent weights (`font-bold`, `font-extrabold`, or `font-black`).
  - **Font Pairing**: Headers and subheads are ideal places to pair a second font. Ensure logical pairing and strong contrast.
- **Text Inputs & Textareas**: Font size MUST be at least 1rem (16px) to prevent iOS Safari from auto-zooming on focus.
- **Line Height (Leading)**:
  - Standard body text ratio should be 1.5 to 1.7.
  - **Text-Heavy Pages**: Prefer Body 1.125rem (18px) and Line-height 1.6 - 1.7 to minimize eye strain.
  - **Interactive-Heavy Pages**: Prefer Body 1rem (16px) and Line-height 1.5 for compact, high-density layouts.

## 📏 Layout, Spacing & Padding
- **Mandatory Pre-Flight Rule Check (Check Rule Mỗi Khi Tạo Trang)**: Mỗi khi tạo mới hoặc thiết kế bất kỳ trang nào, Agent BẮT BUỘC phải đọc và kiểm tra lại hệ thống khoảng cách (Padding/Margin Scale), hệ thống lưới (Grid Rhythm), và Bảng màu sắc thiết kế Global của dự án để đảm bảo tính nhất quán tuyệt đối.
- **Utility Class Priority**: ALWAYS prefer existing framework/theme classes
  such as `p-4`, `text-lg`, `gap-4`, and `rounded-md`. This shared scale is the
  source of truth for consistent spacing, typography, sizing, and radius.

- **Primary Gap Rhythm**: Use `gap-4` as the default gap for components, grids,
  and ordinary content groups. Use `gap-2` only for tightly related controls
  and `gap-6`/`gap-8` only when a larger hierarchy boundary clearly requires it.
- **Arbitrary Value Ban**: DO NOT use arbitrary fixed-pixel utilities such as
  `p-[18px]`, `text-[17px]`, or `w-[347px]` when an existing class or design
  token can express the intent.
- **Fixed-Pixel Exceptions**: Fixed `px` values are allowed only for hairline
  borders such as `border-[1px]`, blur/shadow tuning, or very small radii that
  require pixel-level sharpness. If the same exception appears more than once,
  promote it to a named theme token or reusable class.
- **4-Point Spacing Scale**: Stay on the framework scale (`p-1`, `p-2`, `p-3`,
  `p-4`, `p-5`, `p-6`, `p-8`, `p-10`, `p-12`, `p-16`). Keep equivalent values
  on the shared 4px rhythm; do not invent page-local spacing.
- **Hero Section**: Limit top padding (max `pt-24` on desktop).
- **Anti-Center Bias**: Avoid boring centered Hero layout unless it's a manifesto page. Prefer Split Screen or Asymmetric layouts.
- **Eyebrow Restraint**: FORBIDDEN to overuse "eyebrow" headings. Max 1 eyebrow per 3 sections.
- **Bento Grid**: Bento grids must have rhythm. Number of cells must match content. No empty cells. Diversify cells (real images, gradients, text).
- **Zigzag Ban**: Max 2 consecutive sections using alternating image-text (zigzag) layouts.
- **Core Padding Guidelines**:
  - **Buttons (CTAs)**: Vertical padding of 0.5rem (8px), horizontal padding of 1rem (16px).
  - **Page Containers**: Prefer `px-4 md:px-6 lg:px-8`.
  - **Cards & Small Containers**: Prefer `p-4`, increasing to `p-6` only when the
    component hierarchy or viewport needs more room.
  - **Form Fields**: Use `gap-4`; use `gap-2` for icon-label or helper-text pairs.
  - **Page Sections/Containers**: Vertical padding (py) should be generous, ranging from 2rem (32px) to 4rem (64px) to let layouts breathe.

## 📱 Responsive System
- Design mobile-first and use the project's established `sm`, `md`, `lg`, `xl`,
  and `2xl` breakpoints. Add a breakpoint only when content demonstrates a
  reusable need.
- Let shared layout and component primitives own their responsive behavior.
  Avoid page-specific breakpoint patches for behavior already owned upstream.

## 🔢 Minimize Font-size Variations (Consistency First)
- **Max 4 Font Sizes**: Limit font variations on a single page to a maximum of 4 sizes:
  1. **Header Size**: Main headings (H1) and subheaders (H2, H3).
  2. **Default/Body Size**: Standard body text, and interactive controls (textboxes, dropdowns, buttons, navigation menus). Keep these strictly uniform.
  3. **Secondary Size**: ~2px smaller than default (usually 0.875rem / 14px). Used for secondary descriptions, captions, metadata, or supporting info.
  4. **Tertiary/Label/Wildcard Size**: Smallest size (usually 0.75rem - 0.8rem / 12px - 13px) for capitalized labels, tags, or deep hierarchical items to balance visual weight.
- **Strict Consistency**: Default to uniformity. Do not introduce arbitrary font sizes.

## 🧱 Core Components (Atomic) & Accessibility
- **RULE TỐI CAO: Reuse First & Page Cleanliness**:
  - Bắt buộc kiểm tra kỹ hệ thống component có sẵn trước khi tạo mới. Nếu đã có component tương tự, PHẢI sử dụng lại hoặc mở rộng qua props/variants thay vì tự ý tạo mới hoặc nhân bản code.
  - TUYỆT ĐỐI KHÔNG tự ý viết code tạo UI form, card design, hoặc các khối giao diện chi tiết trực tiếp bên trong các file Page (ví dụ `page.tsx`, `index.html`, v.v.). Page chỉ đóng vai trò làm layout container kết nối, truyền props, quản lý high-level state và fetching dữ liệu. Mọi form, card, widget phải được tách biệt hoàn toàn thành các component con độc lập trong thư mục components.
- **Forms**: Use a shared field contract for label, control, helper text, error,
  required, disabled, read-only, success, and loading states.
- **Tables**: Use a shared table/data-table primitive for loading, empty state,
  pagination, sorting, filtering, row actions, selection, responsiveness, and
  data formatting as applicable.
- **Dialogs & Drawers**: Use shared shell/header/content/footer primitives.
  Centralize overlay, width, padding, radius, and motion.
- **Buttons (CTAs)**:
  - FORBIDDEN to wrap button text on desktop. Button labels max 3 words (e.g., `Get Started`).
  - FORBIDDEN to have 2 CTAs with the same intent on the same page (choose only one label).
  - Minimum WCAG AA contrast ratio 4.5:1 (Do not use white text on light grey background).
- **Interactive UI States & Skeleton Loading**:
  - BẮT BUỘC áp dụng **Skeleton Loading** cho tất cả các component có tải dữ liệu bất đồng bộ (async API call). Nghiêm cấm dùng spinner quay tròn generic hoặc text loading thô sơ cho toàn bộ vùng nội dung lớn.
  - Thiết kế của Skeleton Loader phải khớp 1:1 với kích thước, bo góc, cấu trúc phân cấp và layout của component thực tế khi hiển thị dữ liệu xong nhằm tránh hiện tượng giật lắc bố cục (layout shift).
  - Tactile Feedback: Use built-in utilities such as `active:translate-y-px`
    or `active:scale-95` for physical button feedback.
- **Images**: REQUIRED to have real images (from image gen tools, Unsplash, Picsum). FORBIDDEN to use div fake screenshots.

## ✨ Micro-animations
- Use `framer-motion` or `gsap` intentionally.
- Animations must respect `prefers-reduced-motion`.
- FORBIDDEN to repeat marquee texts more than once per page.

## 🎭 Design Style Presets (Khẩu Vị & Phong Cách Thiết Kế Tùy Chọn)
Mặc định, mọi thiết kế giao diện đều BẮT BUỘC tuân thủ các nguyên tắc cốt lõi **Anti-AI Slop** (Zero-Annotation, Bento Grid, 1 Accent Color, cấm tím neon AI, cấm 3-card lặp lại vô nghĩa, cấm H1 Inter).
Khi người dùng hoặc dự án yêu cầu một khẩu vị/phong cách thẩm mỹ cụ thể, Agent áp dụng một trong các Preset chuẩn hóa dưới đây mà không vi phạm các rào chắn Anti-AI Slop:

### 1. Preset Minimalist Editorial (Tối Giản Bản In & Thanh Lịch)
- **Cảm hứng**: Tạp chí kiến trúc, Notion, Linear, iA Writer.
- **Màu sắc**: Warm monochrome. Nền trắng ấm (`#FFFFFF`) hoặc off-white/bone (`#FBFBFA` / `#F7F6F3`), text off-black (`#111111` / `#2F3437`). Điểm xuyết spot pastels rất nhạt (`#FDEBEC`, `#E1F3FE`, `#EDF3EC`) cho tag/badge.
- **Bóng đổ & Hiệu ứng**: Cực kỳ phẳng (Ultra-flat). Không dùng drop shadows mặc định của Tailwind (`shadow-md`, `shadow-lg` bị cấm). Viền mảnh `1px solid #EAEAEA`.
- **Typography**: Tương phản mạnh. Headline có thể dùng Editorial Serif (`Newsreader`, `Instrument Serif`, `Playfair Display`) với `letter-spacing: -0.02em`. Body dùng Sans-serif hình học (`Geist`, `SF Pro`).

### 2. Preset High-End Agency & Bento 2.0 (Agency Công Nghệ Cao Cấp)
- **Cảm hứng**: Apple, Vercel, Stripe, Raycast.
- **Bố cục**: Asymmetric Bento Grid (chia tỉ lệ so le 2:1 hoặc 70/30). Các card dẫn dắt luồng mắt, không chia 3 cột bằng nhau tẻ nhạt.
- **Vật liệu & Chiều sâu**: Diffusion Shadow (`shadow-[0_20px_40px_-15px_rgba(0,0,0,0.05)]`). Khi dùng kính mờ, thêm viền khúc xạ phản chiếu 1px inner border (`border-white/10`).
- **Typography**: Display sans-serif đanh thép (`Geist`, `Cabinet Grotesk`, `Satoshi`) với `tracking-tight`. Tuyệt đối cấm Serif trên dashboard.
- **Tương tác**: Phản hồi xúc giác `active:scale-[0.98]`, spring physics mượt mà.

### 3. Preset Industrial Brutalist (Kỹ Thuật Thô Ráp & Terminal)
- **Cảm hứng**: Bloomberg Terminal, Teenage Engineering, declassified blueprints.
- **Thích hợp cho**: Dashboard dữ liệu dày đặc, công cụ DevOps, CLI, tài chính chuyên sâu.
- **Lưới & Viền**: Rigid Grids, borders sắc cạnh (bo góc 0px hoặc 2px, cấm bo góc tròn lớn). Đường phân chia 1px dứt khoát.
- **Typography**: Monospace làm chủ đạo cho toàn bộ số liệu và nhãn (`Geist Mono`, `JetBrains Mono`). Chữ in hoa (all-caps) có khoảng cách dãn rộng (`tracking-widest`).
- **Màu sắc**: Đen than chì, xám kim loại, màu nhấn cảnh báo kỹ thuật (Amber, Signal Green).

### 4. Preset Cinematic / Showcase (Sự Kiện & Trình Diễn)
- **Cảm hứng**: Awwwards Site of the Day, Apple Special Events.
- **Chuyển động**: GSAP ScrollTrigger hoặc Three.js canvas cho phần Hero/Storytelling.
- **Quy tắc an toàn**: Luôn cô lập logic chuyển động nặng trong leaf client component có khối dọn dẹp (cleanup), tôn trọng tuyệt đối `prefers-reduced-motion`.
