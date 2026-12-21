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
        equation = self.parser.clean(equation)
        tokens = self.parser.tokenize(equation)
        self.equation = tokens

    def calculate(self) -> float:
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

    def _collapse_minuses(self, tokens) -> list[Token]:
        result: list[Token] = []
        for token in tokens:
            if (
                self._is_sign_minus(token)
                and result
                and self._is_sign_minus(result[-1])
            ):
                result.pop()  # two sign minuses cancel out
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
