from sloperator.runner import run_source


def test_unary_minus_on_boolean_is_a_runtime_error():
    result = run_source("hallucinate(-✅)✨")

    assert result.exit_code == 1
    assert result.stderr == (
        "SlopLang runtime error at line 1: "
        "operand of unary '-' must be a number, got boolean\n"
    )
