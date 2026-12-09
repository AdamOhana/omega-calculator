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
