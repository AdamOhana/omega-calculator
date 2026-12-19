from calculator_scripts.operators import *
from calculator_scripts.input_processing import (
    InputParser, Token, OperatorToken,
)
from calculator_scripts.postfix import infix_to_postfix, evaluate_postfix
from calculator_scripts.validator import Validator


class Calculator:

    def __init__(self):
        operator_table: dict[str, Operator] = {
            '+': Add(),
            '-': Subtract(),
            '*': Multiply(),
            '/': Divide(),
            '^': Power(),
            '%': Modulo(),
            '$': Maximum(),
            '&': Minimum(),
            '@': Average(),
            '~': Negate(),
            '!': Factorial(),
            '#': Sum()
        }
        self.parser = InputParser(operator_table)
        self.equation: list[Token] | None = None
        self.validator = Validator(operator_table)

    def set_equation(self, equation: str):
        equation = self.parser.clean(equation)
        tokens = self.parser.tokenize(equation)
        self.equation = tokens

    def calculate(self) -> float:
        if self.equation is None:
            return 0
        self.validate()
        print(self.equation)
        self.equation = self.collapse_minuses(self.equation)
        postfix_equation = infix_to_postfix(self.equation)
        result = evaluate_postfix(postfix_equation)
        return result

    @staticmethod
    def is_sign_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(token.operator, SignMinus)

    @staticmethod
    def is_unary_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(token.operator, UnaryMinus)

    def collapse_minuses(self, tokens) -> list[Token]:
        result: list[Token] = []
        for token in tokens:
            if self.is_sign_minus(token) and result and self.is_sign_minus(result[-1]):
                result.pop()  # two sign minuses cancel out
            elif self.is_unary_minus(token) and result and self.is_unary_minus(result[-1]):
                result.pop()
            else:
                result.append(token)
        return result

    def validate(self) -> None:
        self.validator.validate(self.equation)
