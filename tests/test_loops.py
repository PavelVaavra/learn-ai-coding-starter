from sloperator.runner import run_source


def test_false_ralph_condition_skips_the_loop_body():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""
    result = run_source(source)
    assert result.stdout == ""
