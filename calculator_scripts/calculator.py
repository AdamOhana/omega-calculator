from calculator_scripts.operators import *
from calculator_scripts.input_processing import (
    InputParser, Token, OperatorToken,
    NumberToken, OpenParenToken, CloseParenToken
)


class Calculator:
    legal_chars: dict[str, Operator] = {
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
    }
    parser = InputParser(legal_chars)
    equation: list[Token] = None

    def set_equation(self, equation: str):
        equation = self.parser.clean(equation)
        tokens = self.parser.tokenize(equation)
        tokens = self.collapse_minuses(tokens)
        self.equation = tokens

    def calculate(self) -> float:
        self.validate()
        postfix_equation = self.to_postfix()
        a: float
        b:float
        operands = []
        for token in postfix_equation:
            match token:
                case NumberToken():
                    operands.append(token.value)
                case OperatorToken():
                    operation = token.operator
                    match operation:
                        case UnaryOperator():
                            a = operands.pop()
                            result = operation.compute(a)
                            operands.append(result)
                        case BinaryOperator():
                            b = operands.pop()
                            a = operands.pop()
                            result = operation.compute(a, b)
                            operands.append(result)
        return operands.pop()


    @staticmethod
    def is_sign_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(token.operator, SignMinus)

    @staticmethod
    def is_unary_minus(token: Token) -> bool:
        return isinstance(token, OperatorToken) and isinstance(token.operator, UnaryMinus)

    def collapse_minuses(self, tokens) -> list[Token]:
        result: list[Token] = []
        for token in tokens:
            print(result)
            if self.is_sign_minus(token) and result and self.is_sign_minus(result[-1]):
                result.pop()  # two sign minuses cancel out
            elif self.is_unary_minus(token) and result and self.is_unary_minus(result[-1]):
                result.pop()
            else:
                result.append(token)
        return result


    def validate(self) -> None: ...
    def to_postfix(self) -> list[Token]:
        output: list[Token] = []
        stack: list[Token] = []

        for token in self.equation:
            match token:
                case NumberToken():
                    output.append(token)

                case OpenParenToken():
                    stack.append(token)

                case OperatorToken():
                    while (stack
                           and isinstance(stack[-1], OperatorToken)
                           and stack[-1].operator.precedence >= token.operator.precedence):
                        output.append(stack.pop())
                    stack.append(token)

                case CloseParenToken():
                    while stack and not isinstance(stack[-1], OpenParenToken):
                        output.append(stack.pop())
                    if not stack:
                        raise ValueError("Mismatched parentheses")
                    stack.pop()  # discard the '('

        while stack:
            top = stack.pop()
            if isinstance(top, OpenParenToken):
                raise ValueError("Mismatched parentheses")
            output.append(top)

        print(output)
        return output