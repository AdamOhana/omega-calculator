from operators import Operator
from input_processing import (
    Token, NumberToken, OperatorToken,
    OpenParenToken, CloseParenToken
)

class Validator:
    equation: list[Token]
    def __init__(self, legal_chars: dict[str, Operator]):
        self.legal_set: set[str] = set(legal_chars)

    def validate(self, equation: list[Token]) -> None:
        self.equation = equation
