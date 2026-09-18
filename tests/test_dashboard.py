import os
from pathlib import Path
import pytest

from bro_skills.dashboard import (
    TaskItem,
    FeatureTasks,
    TaskParser,
    TerminalDashboardRenderer,
    run_dashboard,
)


def test_task_item_and_feature_tasks():
    t1 = TaskItem("T01", "Design API schema", "done", agent="architect", phase="Phase 1")
    t2 = TaskItem("T02", "Implement auth controller", "in_progress", agent="backend", phase="Phase 1")
    t3 = TaskItem("T03", "Write unit tests", "todo", agent="qa_tester", phase="Phase 2")

    feat = FeatureTasks("auth-system", "tasks.md")
    feat.tasks.extend([t1, t2, t3])

    assert feat.total == 3
    assert feat.done == 1
    assert feat.in_progress == 1
    assert feat.todo == 1
    assert feat.progress_percent == 33


def test_task_parser_discover_and_parse(tmp_path: Path):
    specs_dir = tmp_path / ".agents" / "specs" / "user-profile"
    specs_dir.mkdir(parents=True)
    tasks_file = specs_dir / "tasks.md"

    tasks_content = """# Tasks: User Profile Feature

## Phase 1: Setup
- [x] T01: Initialize user profile schema <!-- @agent:database -->
- [x] T02: Create profile API endpoints @agent:backend

## Phase 2: Frontend & Testing
- [/] T03: Build profile avatar component <!-- @agent:frontend -->
- [-] T04: Connect avatar upload with S3 @agent:backend
- [ ] T05: Write E2E Cypress tests @agent:qa_tester
- [ ] T06: Deploy to staging
"""
    tasks_file.write_text(tasks_content, encoding="utf-8")

    features = TaskParser.discover_features(str(tmp_path))
    assert len(features) == 1

    f = features[0]
    assert f.feature_name == "user-profile"
    assert f.total == 6
    assert f.done == 2
    assert f.in_progress == 2
    assert f.todo == 2
    assert f.progress_percent == 33

    # Check tasks details
    t1 = f.tasks[0]
    assert t1.task_id == "T01"
    assert t1.agent == "database"
    assert t1.status == "done"

    t3 = f.tasks[2]
    assert t3.task_id == "T03"
    assert t3.agent == "frontend"
    assert t3.status == "in_progress"

    t5 = f.tasks[4]
    assert t5.task_id == "T05"
    assert t5.agent == "qa_tester"
    assert t5.status == "todo"


def test_terminal_dashboard_renderer():
    feat = FeatureTasks("search-v2", "tasks.md")
    feat.tasks.append(TaskItem("T01", "Build Elasticsearch mapping", "done", agent="database"))
    feat.tasks.append(TaskItem("T02", "Search query debounce hook", "in_progress", agent="frontend"))
    feat.tasks.append(TaskItem("T03", "Fuzzy search endpoint", "todo", agent="backend"))

    rendered = TerminalDashboardRenderer.render_feature(feat, terminal_width=90)
    assert "FEATURE: search-v2" in rendered
    assert "TO DO" in rendered
    assert "IN PROGRESS" in rendered
    assert "DONE" in rendered
    assert "Elasticsearch" in rendered
    assert "debounce" in rendered


def test_run_dashboard_function(tmp_path: Path):
    specs_dir = tmp_path / ".agents" / "specs" / "billing"
    specs_dir.mkdir(parents=True)
    (specs_dir / "tasks.md").write_text("- [x] Connect Stripe API\n- [ ] Add invoice webhook", encoding="utf-8")

    output_lines = []
    result = run_dashboard(str(tmp_path), print_fn=lambda msg: output_lines.append(str(msg)))

    assert result["features_count"] == 1
    assert result["total_tasks"] == 2
    assert result["done"] == 1
    assert result["todo"] == 1
    assert result["progress_percent"] == 50
    assert any("billing" in line for line in output_lines)


def test_run_dashboard_empty_dir(tmp_path: Path):
    output_lines = []
    result = run_dashboard(str(tmp_path), print_fn=lambda msg: output_lines.append(str(msg)))

    assert result["features_count"] == 0
    assert result["total_tasks"] == 0
    assert any("Không tìm thấy" in line for line in output_lines)
