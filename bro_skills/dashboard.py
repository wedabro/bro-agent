"""
Terminal TUI Dashboard - Kanban Task Board for Spec-Driven Development.
Parses tasks.md in .agents/specs/ and renders terminal-based progress tracking.
Zero external dependencies - Uses Python standard library only.
"""

import os
import re
import glob
import shutil
from typing import List, Dict, Optional, Any


class TaskItem:
    def __init__(self, task_id: str, description: str, status: str, agent: Optional[str] = None, phase: Optional[str] = None):
        self.task_id = task_id
        self.description = description
        self.status = status  # 'todo', 'in_progress', 'done'
        self.agent = agent
        self.phase = phase

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "description": self.description,
            "status": self.status,
            "agent": self.agent,
            "phase": self.phase,
        }


class FeatureTasks:
    def __init__(self, feature_name: str, tasks_file: str):
        self.feature_name = feature_name
        self.tasks_file = tasks_file
        self.tasks: List[TaskItem] = []

    @property
    def total(self) -> int:
        return len(self.tasks)

    @property
    def done(self) -> int:
        return sum(1 for t in self.tasks if t.status == "done")

    @property
    def in_progress(self) -> int:
        return sum(1 for t in self.tasks if t.status == "in_progress")

    @property
    def todo(self) -> int:
        return sum(1 for t in self.tasks if t.status == "todo")

    @property
    def progress_percent(self) -> int:
        if self.total == 0:
            return 0
        return int((self.done / self.total) * 100)


class TaskParser:
    """Parses markdown task files into structured TaskItem objects."""

    TASK_PATTERN = re.compile(r"^\s*-\s*\[([ xX/\-])\]\s*(.*)$")
    AGENT_PATTERN = re.compile(r"(?:<!--\s*@agent:([a-zA-Z0-9_\-]+)\s*-->|@agent:([a-zA-Z0-9_\-]+))")
    PHASE_PATTERN = re.compile(r"^#{1,3}\s+(Phase\s+\d+[^#\n]*|Setup[^#\n]*|Implementation[^#\n]*|Testing[^#\n]*)", re.IGNORECASE)

    @classmethod
    def parse_file(cls, file_path: str, feature_name: str) -> FeatureTasks:
        feature = FeatureTasks(feature_name, file_path)
        if not os.path.exists(file_path):
            return feature

        current_phase = "General"
        task_counter = 1

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                for line in f:
                    line_clean = line.rstrip()

                    phase_match = cls.PHASE_PATTERN.match(line_clean)
                    if phase_match:
                        current_phase = phase_match.group(1).strip()
                        continue

                    task_match = cls.TASK_PATTERN.match(line_clean)
                    if task_match:
                        mark = task_match.group(1)
                        raw_desc = task_match.group(2).strip()

                        # Determine status
                        if mark in ("x", "X"):
                            status = "done"
                        elif mark in ("/", "-"):
                            status = "in_progress"
                        else:
                            status = "todo"

                        # Extract agent if present
                        agent = None
                        agent_match = cls.AGENT_PATTERN.search(raw_desc)
                        if agent_match:
                            agent = agent_match.group(1) or agent_match.group(2)
                            # Strip the agent annotation from display description
                            raw_desc = cls.AGENT_PATTERN.sub("", raw_desc).strip()

                        task_id = f"T{task_counter:02d}"
                        # If description starts with an existing ID e.g. "Task 1.1:" or "T1:", preserve it
                        id_prefix_match = re.match(r"^(Task\s+[\d.]+|T\d+):\s*", raw_desc, re.IGNORECASE)
                        if id_prefix_match:
                            task_id = id_prefix_match.group(1)
                            raw_desc = raw_desc[id_prefix_match.end():]

                        task_item = TaskItem(
                            task_id=task_id,
                            description=raw_desc,
                            status=status,
                            agent=agent,
                            phase=current_phase,
                        )
                        feature.tasks.append(task_item)
                        task_counter += 1
        except OSError:
            pass

        return feature

    @classmethod
    def discover_features(cls, target_dir: str, feature_filter: Optional[str] = None) -> List[FeatureTasks]:
        specs_dir = os.path.join(target_dir, ".agents", "specs")
        features: List[FeatureTasks] = []

        if not os.path.isdir(specs_dir):
            return features

        # Case 1: Subdirectories in .agents/specs/[feature]/tasks.md
        subdirs = sorted([d for d in os.listdir(specs_dir) if os.path.isdir(os.path.join(specs_dir, d))])
        for sdir in subdirs:
            if feature_filter and feature_filter.lower() not in sdir.lower():
                continue
            tasks_md = os.path.join(specs_dir, sdir, "tasks.md")
            if os.path.exists(tasks_md):
                features.append(cls.parse_file(tasks_md, sdir))

        # Case 2: Directly in .agents/specs/tasks.md
        root_tasks_md = os.path.join(specs_dir, "tasks.md")
        if os.path.exists(root_tasks_md) and not any(f.tasks_file == root_tasks_md for f in features):
            if not feature_filter or feature_filter.lower() in "default":
                features.append(cls.parse_file(root_tasks_md, "default"))

        return features


class TerminalDashboardRenderer:
    """Renders a visual Kanban board with ANSI colors and UTF-8 box characters."""

    # ANSI styles
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Colors
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    GRAY = "\033[90m"
    WHITE = "\033[97m"
    RED = "\033[91m"

    @classmethod
    def progress_bar(cls, percent: int, width: int = 24) -> str:
        filled = int(width * percent / 100)
        empty = width - filled
        bar = f"{cls.GREEN}{'█' * filled}{cls.GRAY}{'░' * empty}{cls.RESET}"
        return f"[{bar}] {cls.BOLD}{percent:3d}%{cls.RESET}"

    @classmethod
    def wrap_text(cls, text: str, max_len: int) -> List[str]:
        if len(text) <= max_len:
            return [text]
        words = text.split()
        lines = []
        current_line = ""
        for word in words:
            if len(current_line) + len(word) + 1 <= max_len:
                current_line = f"{current_line} {word}" if current_line else word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        return lines or [text[:max_len]]

    @classmethod
    def render_feature(cls, feature: FeatureTasks, terminal_width: Optional[int] = None) -> str:
        if not terminal_width:
            terminal_width = shutil.get_terminal_size((100, 24)).columns

        width = max(84, min(terminal_width - 4, 120))
        lines: List[str] = []

        # Header block
        lines.append(f"\n{cls.BOLD}{cls.CYAN}📌 FEATURE: {feature.feature_name}{cls.RESET} ({feature.tasks_file})")
        lines.append(f"   Progress: {cls.progress_bar(feature.progress_percent, 25)}  "
                     f"{cls.GREEN}Done: {feature.done}{cls.RESET} | "
                     f"{cls.YELLOW}In-Progress: {feature.in_progress}{cls.RESET} | "
                     f"{cls.GRAY}Todo: {feature.todo}{cls.RESET} | "
                     f"Total: {feature.total}")

        # Kanban columns: TODO, IN_PROGRESS, DONE
        col_width = (width - 4) // 3
        inner_width = col_width - 2

        todo_items = [t for t in feature.tasks if t.status == "todo"]
        prog_items = [t for t in feature.tasks if t.status == "in_progress"]
        done_items = [t for t in feature.tasks if t.status == "done"]

        # Box headers
        top_border = f"┌{'─' * col_width}┬{'─' * col_width}┬{'─' * col_width}┐"
        col_title = (
            f"│{cls.BOLD}{cls.WHITE} 📋 TO DO ({len(todo_items):2d})".ljust(col_width + len(cls.BOLD) + len(cls.WHITE)) + cls.RESET +
            f"│{cls.BOLD}{cls.YELLOW} ⏳ IN PROGRESS ({len(prog_items):2d})".ljust(col_width + len(cls.BOLD) + len(cls.YELLOW)) + cls.RESET +
            f"│{cls.BOLD}{cls.GREEN} ✅ DONE ({len(done_items):2d})".ljust(col_width + len(cls.BOLD) + len(cls.GREEN)) + cls.RESET + "│"
        )
        sep_border = f"├{'─' * col_width}┼{'─' * col_width}┼{'─' * col_width}┤"

        lines.append(top_border)
        lines.append(col_title)
        lines.append(sep_border)

        # Build cards per column
        def format_cards(items: List[TaskItem], color: str) -> List[str]:
            card_lines = []
            for item in items:
                agent_tag = f"[{item.agent}] " if item.agent else ""
                card_title = f"{item.task_id}: {agent_tag}{item.description}"
                wrapped = cls.wrap_text(card_title, inner_width)
                for w in wrapped:
                    card_lines.append(f"{color}{w}{cls.RESET}")
                card_lines.append("")  # Empty separator between tasks
            return card_lines

        c1 = format_cards(todo_items, cls.WHITE)
        c2 = format_cards(prog_items, cls.YELLOW)
        c3 = format_cards(done_items, cls.GREEN)

        max_rows = max(len(c1), len(c2), len(c3), 1)

        for row_idx in range(max_rows):
            cell1 = c1[row_idx] if row_idx < len(c1) else ""
            cell2 = c2[row_idx] if row_idx < len(c2) else ""
            cell3 = c3[row_idx] if row_idx < len(c3) else ""

            def pad_cell(content: str, target_len: int) -> str:
                visible_len = len(re.sub(r"\033\[[0-9;]*m", "", content))
                padding = max(0, target_len - visible_len)
                return content + (" " * padding)

            line_str = (
                f"│ {pad_cell(cell1, inner_width)} "
                f"│ {pad_cell(cell2, inner_width)} "
                f"│ {pad_cell(cell3, inner_width)} │"
            )
            lines.append(line_str)

        bot_border = f"└{'─' * col_width}┴{'─' * col_width}┴{'─' * col_width}┘"
        lines.append(bot_border)

        return "\n".join(lines)


def run_dashboard(target_dir: str = ".", feature: Optional[str] = None, print_fn=print) -> Dict[str, Any]:
    """Execute status dashboard command and display Kanban TUI."""
    features = TaskParser.discover_features(target_dir, feature_filter=feature)

    total_tasks = sum(f.total for f in features)
    total_done = sum(f.done for f in features)
    total_prog = sum(f.in_progress for f in features)
    total_todo = sum(f.todo for f in features)

    overall_percent = int((total_done / total_tasks) * 100) if total_tasks > 0 else 0

    print_fn(f"\n{TerminalDashboardRenderer.BOLD}🚀 BRO-SKILLS TASK DASHBOARD{TerminalDashboardRenderer.RESET}")
    print_fn("═" * 70)

    if not features:
        print_fn(f"\n{TerminalDashboardRenderer.YELLOW}ℹ️  Không tìm thấy tài liệu tasks.md nào trong .agents/specs/{TerminalDashboardRenderer.RESET}")
        print_fn("👉 Để khởi tạo và lập kế hoạch công việc theo chuẩn Spec-Kit, hãy chạy:")
        print_fn("   1. Khởi tạo cấu trúc:   bro-skills init")
        print_fn("   2. Soạn đặc tả:        /02-speckit.specify <tính năng>")
        print_fn("   3. Lập kế hoạch:       /04-speckit.plan")
        print_fn("   4. Bẻ nhỏ nhiệm vụ:    /05-speckit.tasks\n")
        return {
            "features_count": 0,
            "total_tasks": 0,
            "done": 0,
            "in_progress": 0,
            "todo": 0,
            "progress_percent": 0,
            "features": [],
        }

    for feat in features:
        print_fn(TerminalDashboardRenderer.render_feature(feat))

    # Overall Summary footer
    print_fn(f"\n{TerminalDashboardRenderer.BOLD}📊 OVERALL SUMMARY ({len(features)} Features):{TerminalDashboardRenderer.RESET}")
    print_fn(f"   {TerminalDashboardRenderer.progress_bar(overall_percent, 30)}")
    print_fn(f"   Total: {total_tasks} | "
             f"{TerminalDashboardRenderer.GREEN}Done: {total_done}{TerminalDashboardRenderer.RESET} | "
             f"{TerminalDashboardRenderer.YELLOW}In-Progress: {total_prog}{TerminalDashboardRenderer.RESET} | "
             f"{TerminalDashboardRenderer.GRAY}Todo: {total_todo}{TerminalDashboardRenderer.RESET}\n")

    return {
        "features_count": len(features),
        "total_tasks": total_tasks,
        "done": total_done,
        "in_progress": total_prog,
        "todo": total_todo,
        "progress_percent": overall_percent,
        "features": [
            {
                "feature": f.feature_name,
                "total": f.total,
                "done": f.done,
                "in_progress": f.in_progress,
                "todo": f.todo,
                "percent": f.progress_percent,
            }
            for f in features
        ],
    }
