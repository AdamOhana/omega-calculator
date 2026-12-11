from operators import Operator
from input_processing import (
    Token, NumberToken, OperatorToken,
    OpenParenToken, CloseParenToken
)
from error_types import SyntaxErrorCustom, InputError


class Validator:
    equation: list[Token]

    def __init__(self, legal_chars: dict[str, Operator]):
        self.legal_set: set[str] = set(legal_chars)

    def validate(self, equation: list[Token]) -> None:
        self.equation = equation

    def _parentheses_check(self) -> None:
        open_positions: list[int] = []
        n = len(self.equation)

        for i, token in enumerate(self.equation):
            if isinstance(token, OpenParenToken):
                open_positions.append(i)
                if i + 1 < n and isinstance(self.equation[i + 1], CloseParenToken):
                    raise SyntaxErrorCustom(f"Empty parentheses '()' at {i}")

            elif isinstance(token, CloseParenToken):
                if not open_positions:
                    raise SyntaxErrorCustom(f"Unmatched ')' with no opening '(' at {i}")
                open_positions.pop()

        if open_positions:
            raise SyntaxErrorCustom("Unclosed '(' with no matching ')'", open_positions[-1])
            raise SyntaxErrorCustom(f"Unclosed '(' with no matching ')' at {open_positions[-1]}")
