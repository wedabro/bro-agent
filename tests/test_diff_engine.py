import os
from pathlib import Path
import pytest

from bro_skills.diff_engine import DiffEngine, DiffResolver
from bro_skills.generator import ProjectGenerator


def test_diff_engine_compute_and_stats():
    old = "Line 1\nLine 2\nLine 3"
    new = "Line 1\nLine 2 (edited)\nLine 3\nLine 4"

    diff_lines = DiffEngine.compute_diff(old, new, "test.md")
    added, removed = DiffEngine.get_diff_stats(diff_lines)

    assert added == 2
    assert removed == 1

    colored = DiffEngine.format_colored_diff(diff_lines)
    assert "\033[92m" in colored  # Green for addition
    assert "\033[91m" in colored  # Red for removal


def test_diff_resolver_identical_content():
    resolver = DiffResolver()
    res = resolver.resolve("test.md", "hello world\n", "hello world\n", interactive=True)
    assert res == "identical"


def test_diff_resolver_non_interactive_default_keep():
    resolver = DiffResolver()
    res = resolver.resolve("test.md", "old content", "new content", interactive=False)
    assert res == "keep"


def test_diff_resolver_interactive_keep():
    # User inputs 'k'
    resolver = DiffResolver(input_fn=lambda prompt: "k", print_fn=lambda msg: None)
    res = resolver.resolve("test.md", "old content", "new content", interactive=True)
    assert res == "keep"


def test_diff_resolver_interactive_overwrite():
    # User inputs 'o'
    resolver = DiffResolver(input_fn=lambda prompt: "o", print_fn=lambda msg: None)
    res = resolver.resolve("test.md", "old content", "new content", interactive=True)
    assert res == "overwrite"


def test_diff_resolver_always_overwrite_flag():
    # User inputs 'a' (all)
    resolver = DiffResolver(input_fn=lambda prompt: "a", print_fn=lambda msg: None)
    res1 = resolver.resolve("file1.md", "old 1", "new 1", interactive=True)
    assert res1 == "overwrite"
    assert resolver.always_overwrite is True

    # Next file should automatically overwrite without prompting
    res2 = resolver.resolve("file2.md", "old 2", "new 2", interactive=True)
    assert res2 == "overwrite"


def test_diff_resolver_always_skip_flag():
    # User inputs 's' (skip/keep all)
    resolver = DiffResolver(input_fn=lambda prompt: "s", print_fn=lambda msg: None)
    res1 = resolver.resolve("file1.md", "old 1", "new 1", interactive=True)
    assert res1 == "keep"
    assert resolver.always_keep is True

    # Next file should automatically keep without prompting
    res2 = resolver.resolve("file2.md", "old 2", "new 2", interactive=True)
    assert res2 == "keep"


def test_generator_integration_with_diff_resolver(tmp_path: Path):
    target = str(tmp_path)
    agents_dir = tmp_path / ".agents" / "memory"
    agents_dir.mkdir(parents=True)
    const_file = agents_dir / "constitution.md"
    const_file.write_text("# My Custom Constitution\nCustom rule 123", encoding="utf-8")

    # Run generator with resolver choosing 'overwrite'
    resolver = DiffResolver(input_fn=lambda prompt: "o", print_fn=lambda msg: None)
    gen = ProjectGenerator(
        target_dir=target,
        project_name="diff-test",
        project_type="simple_script",
        diff_resolver=resolver,
        force=False,
    )
    # Trigger write of constitution
    gen._write_file(str(const_file), "# Updated Incoming Constitution\nNew rule 456")

    # File should have been overwritten because user chose 'o'
    assert "New rule 456" in const_file.read_text(encoding="utf-8")
