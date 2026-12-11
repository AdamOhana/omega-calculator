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
    expects_operand_after: bool = True  # is an operand expected after this token?
    starts_expression: bool = False  # does this token open an "expression start" context?

    def __str__(self) -> str: ...

    def __repr__(self) -> str: ...


class OperatorToken(Token):
    def __init__(self, operator: Operator):
        self.operator = operator
        match operator:
            case BinaryOperator():
                self.expects_operand_after = True
                self.starts_expression = False
            case UnaryOperator():
                if isinstance(self.operator, UnaryMinus):
                    self.starts_expression = True
                    self.expects_operand_after = True
                else:
                    position = operator.position
                    if position == "prefix":
                        self.expects_operand_after = True
                        self.starts_expression = False
                    elif position == "postfix":
                        self.expects_operand_after = False
                        self.starts_expression = False

    def __str__(self) -> str:
        return str(self.operator)

    def __repr__(self) -> str:
        return str(self.operator)


class NumberToken(Token):
    expects_operand_after = False

    def __init__(self, value: str):
        try:
            self.value = float(value)
        except ValueError:
            raise ValueError(f"Invalid number format: {value}")

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self.value)


class OpenParenToken(Token):
    expects_operand_after = True
    starts_expression = True

    def __str__(self) -> str:
        return '('

    def __repr__(self) -> str:
        return '('


class CloseParenToken(Token):
    expects_operand_after = False

    def __str__(self) -> str:
        return ')'

    def __repr__(self) -> str:
        return ')'


class InputParser:
    def __init__(self, legal_chars: dict):
        self.legal_chars = legal_chars

    def clean(self, equation: str) -> str:
        cleaned_equation = remove_whitespace(equation)
        for char in cleaned_equation:
            if char not in self.legal_chars and not char.isdigit() and char not in ".()":
                raise ValueError(f"Illegal character: {char}")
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
                self._resolve_paren(tokens, char)
            else:
                self._resolve_operator(tokens, char, prev)

        if number:
            tokens.append(NumberToken(number))

        return tokens

    def _resolve_operator(self, tokens: list[Token], char: str, prev: Token | None):
        if char == "-":
            self._resolve_minus(tokens, prev)
        else:
            tokens.append(OperatorToken(self.legal_chars[char]))

    def _resolve_paren(self, tokens: list[Token], char: str):
        if char == "(":
            tokens.append(OpenParenToken())
        elif char == ")":
            tokens.append(CloseParenToken())

    def _resolve_minus(self, tokens: list[Token], prev: Token | None):
        if prev is None or prev.starts_expression:
            tokens.append(OperatorToken(UnaryMinus()))
        elif prev.expects_operand_after:
            tokens.append(OperatorToken(SignMinus()))
        else:
            tokens.append(OperatorToken(Subtract()))
