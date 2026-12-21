"""A module purely for the Calculator class and its responsibilities."""

from calculator_scripts.error_types import CalculatorError
from calculator_scripts.input_processing import (
    InputParser,
    OperatorToken,
    Token,
)
from calculator_scripts.operators import (
    Add,
    Average,
    Divide,
    Factorial,
    Maximum,
    Minimum,
    Modulo,
    Multiply,
    Negate,
    Operator,
    Power,
    SignMinus,
    Subtract,
    Sum,
    UnaryMinus,
)
from calculator_scripts.postfix import evaluate_postfix, infix_to_postfix
from calculator_scripts.validator import Validator


class Calculator:
    """The main calculator class.

    Responsible for wiring together the different subclasses
    and methods used in the calculation process.

    Attributes:
        parser: A parser object to turn strings into tokens.
        equation: The list of tokens returned by the parser.
        validator: A validator object to verify and raise
            detailed errors based on user syntax.
    """

    def __init__(self):
        operator_table: dict[str, Operator] = {
            "+": Add(),
            "-": Subtract(),
            "*": Multiply(),
            "/": Divide(),
            "^": Power(),
            "%": Modulo(),
            "$": Maximum(),
            "&": Minimum(),
            "@": Average(),
            "~": Negate(),
            "!": Factorial(),
            "#": Sum(),
        }
        self.parser = InputParser(operator_table)
        self.equation: list[Token] | None = None
        self.validator = Validator()

    def set_equation(self, equation: str):
        """Set the equation attribute to an infix equation of tokens,
        gathered from the users input.
        """
        equation = self.parser.clean(equation)
        tokens = self.parser.tokenize(equation)
        self.equation = tokens

    def calculate(self) -> float:
        """Decide the order of actions done on the equation
        and return the final result.

        Returns:
            result: the final result of the calculation.

        Raises:
            CalculatorError: if the calculation fails.
        """
        if self.equation is None:
            raise CalculatorError("No equation is set.")
        self._validate()
        print(self.equation)
        self.equation = self._collapse_minuses(self.equation)
        postfix_equation = infix_to_postfix(self.equation)
        result = evaluate_postfix(postfix_equation)
        return result

    @staticmethod
    def _is_sign_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(
            token.operator, SignMinus
        )

    @staticmethod
    def _is_unary_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(
            token.operator, UnaryMinus
        )

    def _collapse_minuses(self, tokens: list[Token]) -> list[Token]:
        """Read the equation left to right and remove 2 consecutive
        minuses of the same type.

        This is done because 2 unary minuses or sign minuses in a row
        cancel each other out.
        """
        result: list[Token] = []
        for token in tokens:
            if (
                self._is_sign_minus(token)
                and result
                and self._is_sign_minus(result[-1])
            ):
                result.pop()
            elif (
                self._is_unary_minus(token)
                and result
                and self._is_unary_minus(result[-1])
            ):
                result.pop()
            else:
                result.append(token)
        return result

    def _validate(self) -> None:
        self.validator.validate(self.equation)
