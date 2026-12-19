"""helper for validating and preparing user input"""

from abc import ABC

from calculator_scripts.error_types import InputError
from calculator_scripts.operators import (
    Operator,
    SignMinus,
    Subtract,
    UnaryMinus,
)


def remove_whitespace(text: str) -> str:
    text = "".join(text.split())
    if not text:
        raise InputError("Input text is empty")
    return text


class Token(ABC):
    starts_expression: bool
    expects_left_operand: bool
    expects_right_operand: bool


class OperatorToken(Token):
    def __init__(self, operator: Operator):
        self.starts_expression = operator.starts_expression
        self.expects_left_operand = operator.expects_left_operand
        self.expects_right_operand = operator.expects_right_operand
        self.operator = operator

    def evaluate_using(self, operands: list[float]) -> None:
        result = self.operator.evaluate_using(operands)
        operands.append(result)

    def __str__(self) -> str:
        return str(self.operator)

    def __repr__(self) -> str:
        return str(self.operator)


class NumberToken(Token):
    starts_expression = False
    expects_right_operand = False
    expects_left_operand = False

    def __init__(self, value: str):
        try:
            self.value = float(value)
        except ValueError:
            raise InputError(f"Invalid number format: {value}")

    def evaluate_using(self, operands: list[float]) -> None:
        operands.append(self.value)

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self.value)


class OpenParenToken(Token):
    starts_expression = True
    expects_right_operand = True
    expects_left_operand = False

    def __str__(self) -> str:
        return "("

    def __repr__(self) -> str:
        return "("


class CloseParenToken(Token):
    starts_expression = False
    expects_right_operand = False
    expects_left_operand = True

    def __str__(self) -> str:
        return ")"

    def __repr__(self) -> str:
        return ")"


class InputParser:
    def __init__(self, operator_table: dict):
        self.operator_table = operator_table

    def clean(self, equation: str) -> str:
        cleaned_equation = remove_whitespace(equation)
        for char in cleaned_equation:
            if (
                char not in self.operator_table
                and not char.isdigit()
                and char not in ".()"
            ):
                raise InputError(f"Illegal character: {char}")
        return cleaned_equation

    def tokenize(self, equation: str) -> list[Token]:
        tokens: list[Token] = []
        number = ""

        for char in equation:
            if char.isdigit() or char == ".":
                number += char
                continue

            if number:
                tokens.append(NumberToken(number))
                number = ""

            prev = tokens[-1] if tokens else None

            if char in ("(", ")"):
                InputParser._resolve_paren(tokens, char)
            else:
                self._resolve_operator(tokens, char, prev)

        if number:
            tokens.append(NumberToken(number))

        return tokens

    def _resolve_operator(self, tokens: list[Token], char: str, prev: Token):
        if char == "-":
            InputParser._resolve_minus(tokens, prev)
        else:
            tokens.append(OperatorToken(self.operator_table[char]))

    @staticmethod
    def _resolve_paren(tokens: list[Token], char: str):
        if char == "(":
            tokens.append(OpenParenToken())
        elif char == ")":
            tokens.append(CloseParenToken())

    @staticmethod
    def _resolve_minus(tokens: list[Token], prev: Token | None):
        if prev is None or prev.starts_expression:
            tokens.append(OperatorToken(UnaryMinus()))
        elif prev.expects_right_operand:
            tokens.append(OperatorToken(SignMinus()))
        else:
            tokens.append(OperatorToken(Subtract()))
