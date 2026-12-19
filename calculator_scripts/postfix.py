from calculator_scripts.input_processing import (
    Token, NumberToken, OperatorToken,
    OpenParenToken, CloseParenToken
)
from calculator_scripts.operators import Operator, UnaryOperator, BinaryOperator


def infix_to_postfix(equation: list[Token]) -> list[Token]:
    output: list[Token] = []
    stack: list[Token] = []

    for token in equation:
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
                stack.pop()

    while stack:
        top = stack.pop()
        if isinstance(top, OpenParenToken):
            raise ValueError("Mismatched parentheses")
        output.append(top)

    print(output)
    return output

def evaluate_postfix(postfix_equation: list[Token]) -> float:
    a: float
    b: float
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