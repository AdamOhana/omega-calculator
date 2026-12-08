"""helper for validating and preparing user input"""
from abc import ABC

from calculator_scripts.operators import (
    Operator,
    BinaryOperator,
    UnaryOperator,
    UnaryMinus,
    SignMinus,
    Subtract,
)


def remove_whitespace(text: str) -> str:
    text = "".join(text.split())
    if not text:
        raise ValueError("ERROR: Input text is empty")
    return text


class Token(ABC):
    expects_operand_after: bool  # is an operand expected after this token?
    starts_expression: bool = False  # does this token open an "expression start" context?


class OperatorToken(Token):
    def __init__(self, operator: Operator):
        self.operator = operator
        if isinstance(operator, BinaryOperator):
            self.expects_operand_after = True
        elif isinstance(operator, UnaryOperator):
            if operator.position == "prefix":
                self.expects_operand_after = True
                self.starts_expression = True
        else:
            self.expects_operand_after = False


class NumberToken(Token):
    def __init__(self, value: str):
        try:
            self.value = float(value)
        except ValueError:
            raise ValueError(f"Invalid number format: {value}")


class OpenParenToken(Token):
    expects_operand_after = True
    starts_expression = True


class CloseParenToken(Token):
    expects_operand_after = False


class InputParser:
    def __init__(self, legal_chars: dict):
        self.legal_chars = legal_chars

    # Removes whitespace and checks for illegal characters
    def clean(self, equation: str) -> str:
        cleaned_equation = remove_whitespace(equation)
        for char in cleaned_equation:
            if char not in self.legal_chars and not char.isdigit() and char != ".":
                raise ValueError(f"Illegal character: {char}")
        return cleaned_equation

    def tokenize(self, equation: str) -> list:
        tokens = []
        number = ""

        for char in equation:
            if char.isdigit() or char == '.':
                number += char
            else:
                if number:
                    tokens.append(float(number))
                    number = ""
                tokens.append(char)

        if number:
            tokens.append(float(number))

        return tokens
