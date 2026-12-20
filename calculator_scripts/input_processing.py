"""helper for parsing user input

This Script includes Token classes and the Validator class.
"""

from abc import ABC

from calculator_scripts.error_types import InputError
from calculator_scripts.operators import (
    Operator,
    SignMinus,
    Subtract,
    UnaryMinus,
)


def _remove_whitespace(text: str) -> str:
    """Return text without whitespace. Raise InputError if text is empty."""
    text = "".join(text.split())
    if not text:
        raise InputError("Input text is empty")
    return text


class Token(ABC):
    """Abstract base class for all Tokens.

    Attributes:
        starts_expression: True if the token can start an expression.
        expects_left_operand: True if the token needs an operand before it.
        expects_right_operand: True if the token needs an operand after it.
    """

    starts_expression: bool
    expects_left_operand: bool
    expects_right_operand: bool


class OperatorToken(Token):
    """A token that represents an operator.

    Attributes:
        operator: The operator this token represents.
    """

    def __init__(self, operator: Operator):
        self.starts_expression = operator.starts_expression
        self.expects_left_operand = operator.expects_left_operand
        self.expects_right_operand = operator.expects_right_operand
        self.operator = operator

    def evaluate_using(self, operands: list[float]) -> None:
        """Calls its operand's evaluate_using method
        with the current operand stack and returns the result.
        """
        result = self.operator.evaluate_using(operands)
        operands.append(result)

    def __str__(self) -> str:
        return str(self.operator)

    def __repr__(self) -> str:
        return str(self.operator)


class NumberToken(Token):
    """A token that represents a number (float).

    Attributes:
        value: The number this token represents.
    """

    starts_expression = False
    expects_right_operand = False
    expects_left_operand = False

    def __init__(self, value: str):
        """Turn a string into a float and store in self.value

        Raises:
            InputError: if the string is empty.
        """
        try:
            self.value = float(value)
        except ValueError:
            raise InputError(f"Invalid number format: {value}")

    def evaluate_using(self, operands: list[float]) -> None:
        """Append this tokens value to the operands stack."""
        operands.append(self.value)

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self.value)


class OpenParenToken(Token):
    """A token that represents an open parenthesis."""

    starts_expression = True
    expects_right_operand = True
    expects_left_operand = False

    def __str__(self) -> str:
        return "("

    def __repr__(self) -> str:
        return "("


class CloseParenToken(Token):
    """A token that represents a close parenthesis."""

    starts_expression = False
    expects_right_operand = False
    expects_left_operand = True

    def __str__(self) -> str:
        return ")"

    def __repr__(self) -> str:
        return ")"


class InputParser:
    """The calculators' parser.

    This class is responsible for:
        Cleaning user input (removing whitespace).
        Verifying all characters are legal.
        Parsing the string input into tokens for the final calculation.

    Attributes:
        operator_table: A dictionary that maps legal characters to operators.
    """

    def __init__(self, operator_table: dict):
        self.operator_table = operator_table

    def clean(self, equation: str) -> str:
        """Remove whitespace from equation
        and check for illegal characters.
        """
        cleaned_equation = _remove_whitespace(equation)
        for char in cleaned_equation:
            if (
                char not in self.operator_table
                and not char.isdigit()
                and char not in ".()"
            ):
                raise InputError(f"Illegal character: {char}")
        return cleaned_equation

    def tokenize(self, equation: str) -> list[Token]:
        """Parse the string equation into a list of tokens."""
        tokens: list[Token] = []
        number = ""  # A string builder for the current number.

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
        """Resolve Append the respective TokenOperator for char.

        '-' has several meanings,
        therefore it is handled by a different method.
        """
        if char == "-":
            InputParser._resolve_minus(tokens, prev)
        else:
            tokens.append(OperatorToken(self.operator_table[char]))

    @staticmethod
    def _resolve_paren(tokens: list[Token], char: str):
        """Resolve and append the respective parenthesis token for char."""
        if char == "(":
            tokens.append(OpenParenToken())
        elif char == ")":
            tokens.append(CloseParenToken())

    @staticmethod
    def _resolve_minus(tokens: list[Token], prev: Token | None):
        """Resolve the correct minus operator for char based on prev."""
        if prev is None or prev.starts_expression:
            tokens.append(OperatorToken(UnaryMinus()))
        elif prev.expects_right_operand:
            tokens.append(OperatorToken(SignMinus()))
        else:
            tokens.append(OperatorToken(Subtract()))
