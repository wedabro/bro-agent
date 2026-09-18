"""
Interactive 3-Way Diff Engine for bro-skills.
Provides visual terminal diffs and user prompts when updating customized files.
Zero external dependencies - Uses Python standard library (difflib) only.
"""

import difflib
import os
import re
import sys
from typing import List, Tuple, Optional


class DiffEngine:
    """Calculates and formats colored terminal unified diffs."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    GRAY = "\033[90m"

    @classmethod
    def compute_diff(cls, old_content: str, new_content: str, filename: str = "file") -> List[str]:
        """Compute unified diff lines between old and new text."""
        old_lines = old_content.splitlines(keepends=False)
        new_lines = new_content.splitlines(keepends=False)
        return list(
            difflib.unified_diff(
                old_lines,
                new_lines,
                fromfile=f"local/{filename}",
                tofile=f"incoming/{filename}",
                lineterm="",
            )
        )

    @classmethod
    def get_diff_stats(cls, diff_lines: List[str]) -> Tuple[int, int]:
        """Return (added_lines_count, removed_lines_count)."""
        added = sum(1 for line in diff_lines if line.startswith("+") and not line.startswith("+++"))
        removed = sum(1 for line in diff_lines if line.startswith("-") and not line.startswith("---"))
        return added, removed

    @classmethod
    def format_colored_diff(cls, diff_lines: List[str], max_lines: Optional[int] = None) -> str:
        """Format diff lines with ANSI terminal colors."""
        formatted = []
        lines_to_show = diff_lines if max_lines is None else diff_lines[:max_lines]

        for line in lines_to_show:
            if line.startswith("+++") or line.startswith("---"):
                formatted.append(f"{cls.BOLD}{cls.YELLOW}{line}{cls.RESET}")
            elif line.startswith("@@"):
                formatted.append(f"{cls.CYAN}{line}{cls.RESET}")
            elif line.startswith("+"):
                formatted.append(f"{cls.GREEN}{line}{cls.RESET}")
            elif line.startswith("-"):
                formatted.append(f"{cls.RED}{line}{cls.RESET}")
            else:
                formatted.append(f"{cls.GRAY}{line}{cls.RESET}")

        if max_lines and len(diff_lines) > max_lines:
            formatted.append(f"{cls.GRAY}... and {len(diff_lines) - max_lines} more diff lines{cls.RESET}")

        return "\n".join(formatted)


class DiffResolver:
    """Interactively prompts user to resolve diff conflicts."""

    def __init__(self, force_all: bool = False, keep_all: bool = False, input_fn=None, print_fn=print):
        self.always_overwrite = force_all
        self.always_keep = keep_all
        self.is_custom_input = input_fn is not None
        self.input_fn = input_fn or input
        self.print_fn = print_fn

    def resolve(self, filepath: str, old_content: str, new_content: str, interactive: bool = True) -> str:
        """
        Decide whether to 'keep' or 'overwrite'.
        Options returned: 'keep', 'overwrite', 'identical'
        """
        if old_content.strip() == new_content.strip():
            return "identical"

        if self.always_overwrite:
            return "overwrite"

        if self.always_keep:
            return "keep"

        diff_lines = DiffEngine.compute_diff(old_content, new_content, os.path.basename(filepath))
        added, removed = DiffEngine.get_diff_stats(diff_lines)

        if not interactive:
            return "keep"

        if not self.is_custom_input and not sys.stdin.isatty():
            # Non-interactive terminal: preserve local customized file
            return "keep"

        fname = os.path.basename(filepath)
        self.print_fn(f"\n{DiffEngine.BOLD}{DiffEngine.YELLOW}⚠️  Phát hiện xung đột nội dung: {fname}{DiffEngine.RESET}")
        self.print_fn(f"   Đường dẫn: {filepath}")
        self.print_fn(f"   Thay đổi: {DiffEngine.GREEN}+{added} dòng{DiffEngine.RESET}, {DiffEngine.RED}-{removed} dòng{DiffEngine.RESET}")

        # Show brief preview (first 10 diff lines)
        preview = DiffEngine.format_colored_diff(diff_lines, max_lines=10)
        self.print_fn("\n" + preview + "\n")

        while True:
            self.print_fn("   [K] Giữ nguyên bản cục bộ (Keep local - Mặc định)")
            self.print_fn("   [O] Ghi đè bằng bản mới (Overwrite with incoming)")
            self.print_fn("   [D] Xem toàn bộ Diff chi tiết (View full visual diff)")
            self.print_fn("   [A] Ghi đè TẤT CẢ các file còn lại (Overwrite ALL)")
            self.print_fn("   [S] Giữ nguyên TẤT CẢ các file còn lại (Skip/Keep ALL)")

            try:
                choice = self.input_fn("👉 Lựa chọn của bạn [K/o/d/a/s]: ").strip().lower()
            except (KeyboardInterrupt, EOFError):
                return "keep"

            if not choice or choice in ("k", "keep"):
                return "keep"
            elif choice in ("o", "overwrite"):
                return "overwrite"
            elif choice in ("a", "all"):
                self.always_overwrite = True
                return "overwrite"
            elif choice in ("s", "skip"):
                self.always_keep = True
                return "keep"
            elif choice in ("d", "diff"):
                full_diff = DiffEngine.format_colored_diff(diff_lines)
                self.print_fn("\n" + full_diff + "\n")
            else:
                self.print_fn("❌ Lựa chọn không hợp lệ, vui lòng chọn lại.\n")
