"""Exact stdout for feature demos in examples/."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("equality.slop", "✅\n❌\n❌\n"),
        ("short-circuit.slop", "❌\n✅\n"),
    ],
)
def test_example_output(filename: str, expected: str):
    result = run_source((EXAMPLES / filename).read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == expected
