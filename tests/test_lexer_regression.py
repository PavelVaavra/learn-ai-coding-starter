from sloperator.errors import LexicalError
from sloperator.lexer import TokenType, tokenize
from sloperator.runner import check_program, run_source


def test_check_program_returns_lexical_errors():
    error = check_program("slop x = 1;")

    assert isinstance(error, LexicalError)
    assert error.line == 1
    assert error.message == "semicolons are not supported, end statements with ✨"
    assert str(error) == (
        "SlopLang lexical error at line 1: semicolons are not supported, end statements with ✨"
    )


def test_identifiers_allow_digits_after_the_first_character():
    tokens = tokenize("score2 value_3")

    assert [token.lexeme for token in tokens[:2]] == ["score2", "value_3"]
    assert [token.type for token in tokens[:2]] == [TokenType.IDENTIFIER, TokenType.IDENTIFIER]


def test_variable_names_allow_digits():
    # Regression: identifiers with trailing digits caused a syntax error.
    result = run_source("slop score2 = 40✨\nscore2 = score2 + 2✨\nhallucinate(score2)✨")

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_function_and_parameter_names_allow_digits():
    result = run_source(
        "clanker add2(value1, value2) {\n    ship value1 + value2✨\n}\nhallucinate(add2(40, 2))✨"
    )

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_identifiers_cannot_start_with_a_digit():
    error = check_program("slop 2score = 1✨")

    assert error is not None
    assert (
        str(error)
        == "SlopLang syntax error at line 1: expected a variable name after 'slop', found '2'"
    )
