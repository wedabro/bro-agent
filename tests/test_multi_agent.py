import os
from pathlib import Path
import pytest

from bro_skills.subagents import generate_subagent_profiles
from bro_skills.generator import ProjectGenerator
from bro_skills.templates import doc_tasks_template


def test_subagent_profiles_generation():
    profiles = generate_subagent_profiles(project_name="TestApp", project_type="fullstack")

    expected_agents = [
        "orchestrator.md",
        "architect.md",
        "frontend.md",
        "backend.md",
        "database.md",
        "qa_tester.md",
        "security.md",
    ]

    for agent_file in expected_agents:
        assert agent_file in profiles, f"Missing subagent profile: {agent_file}"
        content = profiles[agent_file]
        assert "---" in content
        assert "name:" in content
        assert "role:" in content
        assert "@agent:" in content


def test_subagent_frontend_zero_annotation_rule():
    profiles = generate_subagent_profiles(project_name="TestApp", project_type="web_public")
    fe_content = profiles["frontend.md"]

    assert "Zero-Annotation & Self-Explanatory UI" in fe_content
    assert "TUYỆT ĐỐI KHÔNG thêm khối chú thích" in fe_content
    assert "Skeleton Loading" in fe_content


def test_tasks_template_has_agent_tags():
    template = doc_tasks_template()
    assert "@agent:architect" in template
    assert "@agent:database" in template
    assert "@agent:backend" in template
    assert "@agent:frontend" in template
    assert "@agent:qa_tester" in template
    assert "@agent:security" in template


def test_generator_creates_all_subagents_in_agents_dir(tmp_path: Path):
    target = str(tmp_path)
    gen = ProjectGenerator(
        target_dir=target,
        project_name="multi-agent-app",
        project_type="fullstack",
        force=True,
    )
    gen.generate()

    agents_dir = tmp_path / ".agents" / "agents"
    assert agents_dir.is_dir()

    expected_files = [
        "registry.json",
        "orchestrator.md",
        "architect.md",
        "frontend.md",
        "backend.md",
        "database.md",
        "qa_tester.md",
        "security.md",
    ]

    for fname in expected_files:
        assert (agents_dir / fname).exists(), f"Expected file {fname} not generated in .agents/agents/"
