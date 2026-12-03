import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“” + “slop”", "slop"),  # — slop
        ("“slop” + “”", "slop"),  # — slop
        ("“café” + “✨”", "café✨"),  # — café✨
    ],
)
def test_plus_joins_strings(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_plus_joins_more_than_two_strings_left_to_right():
    assert run("hallucinate(“slop” + “ ” + “together”)✨") == "slop together\n"
