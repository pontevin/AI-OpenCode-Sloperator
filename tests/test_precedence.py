import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal


def only_expression(source: str) -> Binary:
    (statement,) = parse(tokenize(f"{source}✨"))
    assert isinstance(statement, ExprStmt)
    assert isinstance(statement.expression, Binary)
    return statement.expression


@pytest.mark.parametrize(
    ("source", "outer_operator", "inner_operator", "inner_side"),
    [
        ("1 + 2 * 3", TokenType.PLUS, TokenType.STAR, "right"),
        ("1 - 2 / 3", TokenType.MINUS, TokenType.SLASH, "right"),
        ("1 * 2 + 3", TokenType.PLUS, TokenType.STAR, "left"),
        ("1 / 2 - 3", TokenType.MINUS, TokenType.SLASH, "left"),
    ],
)
def test_multiplication_and_division_precede_addition_and_subtraction(
    source: str,
    outer_operator: TokenType,
    inner_operator: TokenType,
    inner_side: str,
):
    expression = only_expression(source)

    assert expression.operator.type is outer_operator
    inner_expression = expression.right if inner_side == "right" else expression.left
    assert isinstance(inner_expression, Binary)
    assert inner_expression.operator.type is inner_operator
    other_side = expression.left if inner_side == "right" else expression.right
    assert isinstance(other_side, Literal)
    assert isinstance(inner_expression.left, Literal)
    assert isinstance(inner_expression.right, Literal)
