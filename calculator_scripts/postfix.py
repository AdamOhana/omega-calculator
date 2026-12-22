"""A module for handling infix expressions, turning them into postfix
and evaluating them."""

from calculator_scripts.error_types import InternalError
from calculator_scripts.input_processing import (
    CloseParenToken,
    NumberToken,
    OpenParenToken,
    OperatorToken,
    Token,
)


def infix_to_postfix(equation: list[Token]) -> list[Token]:
    """Converts an infix expression into a postfix expression.

    Numbers go to the output right away.
    Operators wait on a stack until an operator of lower or equal
    precedence pops them to the output.
    A closing parenthesis pops all the operators from the stack until it
    hits the opening parenthesis.

    Raises:
        InternalError: If parentheses are mismatched.
    """
    output: list[Token] = []
    stack: list[Token] = []

    for token in equation:
        match token:
            case NumberToken():
                output.append(token)

            case OpenParenToken():
                stack.append(token)

            case OperatorToken():
                while (
                    stack
                    and isinstance(stack[-1], OperatorToken)
                    and stack[-1].operator.precedence
                    >= token.operator.precedence
                ):
                    output.append(stack.pop())
                stack.append(token)

            case CloseParenToken():
                while stack and not isinstance(stack[-1], OpenParenToken):
                    output.append(stack.pop())
                if not stack:
                    raise InternalError("Mismatched parentheses")
                stack.pop()

    while stack:
        top = stack.pop()
        if isinstance(top, OpenParenToken):
            raise InternalError("Mismatched parentheses")
        output.append(top)

    return output


def evaluate_postfix(postfix_equation: list[Token]) -> float:
    """Evaluate a postfix equation (in the form of a token list)
    and return the result.

    Operands are pushed onto the operand stack.
    When an operator is encountered, pass the current operand stack to
    its evaluate method (the method modifies the operand stack in place).

    Raises:
        InternalError:
            - If after the evaluation process more than 1
            operand remains. Only 1 should remain, it being the final result.
            - If the number overflows the float bit limit.
    """
    operands = []
    for token in postfix_equation:
        token.evaluate_using(operands)
        if operands and operands[-1] in (float('inf'), float('-inf')):
            raise InternalError("Number too large to evaluate")

    if len(operands) != 1:
        raise InternalError(
            "Could not evaluate postfix equation correctly"
        )
    return operands.pop()
