"""Tests for Project Types and Attribute Modifiers expansion in bro_skills.registry."""

import pytest
from bro_skills.registry import (
    PROJECT_TYPES,
    BASE_BUILDERS_BY_TYPE,
    MODIFIERS,
    SKILLS_REGISTRY,
    SKILL_ALIASES,
    resolve_builder_skills,
    get_skills_for_project_type,
    get_project_type_info,
)


EXPECTED_MODERN_PROJECT_TYPES = [
    "web_public",
    "web_landing",
    "web_saas",
    "fullstack",
    "wordpress",
    "microservices",
    "desktop_cli",
    "desktop_app",
    "mobile_app",
    "game",
    "ai_agent_swarm",
    "data_engineering",
    "monorepo",
    "iot_embedded",
    "simple_script",
    "custom_infra",
]


def test_all_expected_project_types_exist():
    for pt in EXPECTED_MODERN_PROJECT_TYPES:
        assert pt in PROJECT_TYPES, f"Missing project type: {pt}"
        info = PROJECT_TYPES[pt]
        assert "label" in info, f"Project type {pt} missing 'label'"
        assert "description" in info, f"Project type {pt} missing 'description'"
        assert "includes_skills" in info, f"Project type {pt} missing 'includes_skills'"


def test_base_builders_by_type_covers_all_project_types():
    for pt in PROJECT_TYPES:
        assert pt in BASE_BUILDERS_BY_TYPE, f"BASE_BUILDERS_BY_TYPE missing config for {pt}"


def test_all_base_builders_skills_are_registered():
    all_registered = {s["name"] for s in SKILLS_REGISTRY} | set(SKILL_ALIASES.keys())
    for pt, builders in BASE_BUILDERS_BY_TYPE.items():
        for b in builders:
            assert b in all_registered, f"Project type {pt} references unregistered skill {b}"


def test_ai_agent_swarm_resolves_expected_builders():
    resolved = resolve_builder_skills("ai_agent_swarm")
    expected = {
        "speckit.ai-engineer",
        "speckit.backend",
        "speckit.database",
        "speckit.event-realtime",
        "speckit.sre-observability",
        "speckit.security",
    }
    assert expected <= set(resolved)


def test_data_engineering_resolves_expected_builders():
    resolved = resolve_builder_skills("data_engineering")
    expected = {
        "speckit.data",
        "speckit.database",
        "speckit.backend",
        "speckit.devops",
        "speckit.sre-observability",
    }
    assert expected <= set(resolved)


def test_monorepo_resolves_expected_builders():
    resolved = resolve_builder_skills("monorepo")
    expected = {
        "speckit.architecture",
        "speckit.frontend",
        "speckit.backend",
        "speckit.devops",
        "speckit.database",
    }
    assert expected <= set(resolved)


def test_iot_embedded_resolves_expected_builders():
    resolved = resolve_builder_skills("iot_embedded")
    expected = {
        "speckit.backend",
        "speckit.architecture",
        "speckit.security",
        "speckit.devops",
    }
    assert expected <= set(resolved)


def test_desktop_app_resolves_expected_builders():
    resolved = resolve_builder_skills("desktop_app")
    expected = {
        "speckit.frontend",
        "speckit.uiux",
        "speckit.security",
    }
    assert expected <= set(resolved)


def test_new_modifiers_resolution():
    # Architecture: event_driven
    res_arch = resolve_builder_skills("fullstack", {"architecture": "event_driven"})
    assert "speckit.event-realtime" in res_arch

    # Flag: ai_agent
    res_ai = resolve_builder_skills("fullstack", {"flags": ["ai_agent"]})
    assert {"speckit.ai-engineer", "speckit.event-realtime"} <= set(res_ai)

    # Flag: etl
    res_etl = resolve_builder_skills("fullstack", {"flags": ["etl"]})
    assert {"speckit.data", "speckit.database"} <= set(res_etl)

    # Flag: monorepo
    res_mono = resolve_builder_skills("fullstack", {"flags": ["monorepo"]})
    assert {"speckit.architecture", "speckit.devops"} <= set(res_mono)

    # Flag: edge_wasm
    res_wasm = resolve_builder_skills("fullstack", {"flags": ["edge_wasm"]})
    assert {"speckit.backend", "speckit.devops"} <= set(res_wasm)


def test_get_skills_for_new_project_types():
    for pt in ("ai_agent_swarm", "data_engineering", "monorepo", "iot_embedded", "desktop_app"):
        skills = get_skills_for_project_type(pt)
        skill_names = [s["name"] for s in skills]
        # Must have core skills
        assert "speckit.constitution" in skill_names
        assert "speckit.specify" in skill_names
        assert "speckit.plan" in skill_names
        assert "speckit.tasks" in skill_names
        assert "speckit.implement" in skill_names
        assert "speckit.tester" in skill_names
        assert "speckit.reviewer" in skill_names
        # No duplicates
        assert len(skill_names) == len(set(skill_names))


def test_get_project_type_info_returns_correct_metadata():
    info = get_project_type_info("ai_agent_swarm")
    assert info["label"] == "AI Agent Swarm & Autonomous Systems"
    assert info["use_docker"] is True

    unknown_info = get_project_type_info("non_existent_type")
    assert unknown_info["label"] == "Unknown"
