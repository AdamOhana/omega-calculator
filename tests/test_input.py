"""A test script for possible inputs and edge cases"""

import pytest

from calculator_scripts.calculator import Calculator
from calculator_scripts.error_types import (
    CustomSyntaxError,
    InputError,
    MathError,
)

ERROR_INPUTS = [
    ("", InputError),
    ("          ", InputError),
    ("12 a 4", InputError),
    ("3+*5", CustomSyntaxError),
    ("90 + ", CustomSyntaxError),
    ("3/0", MathError),
]


@pytest.mark.parametrize("equation, expected_error", ERROR_INPUTS)
def test_errors(equation, expected_error) -> None:
    calculator = Calculator()
    with pytest.raises(expected_error):
        calculator.set_equation(equation)
        calculator.calculate()


SIMPLE_INPUTS = [
    ("23+48", 71),
    ("85-37", 48),
    ("12*15", 180),
    ("96/12", 8),
    ("12^2", 144),
    ("47%10", 7),
    ("34$58", 58),
    ("73&29", 29),
    ("40@64", 52),
    ("6!", 720),
    ("~45", -45),
    ("2319#", 15),
    ("-74+120", 46),
    ("25*-4", -100),
    ("5^-2", 0.04),
]


@pytest.mark.parametrize("equation, expected_result", SIMPLE_INPUTS)
def test_simple_inputs(equation: str, expected_result: float) -> None:
    calculator = Calculator()
    calculator.set_equation(equation)
    assert calculator.calculate() == pytest.approx(expected_result)


COMPLEX_INPUTS = [
    ("(12 + 18) * (45 - 15) - (~20)", 920),
    ("(2319#) * 4 + 96 / 12 - 15", 53),
    ("((48 $ 33) * (72 & 19)) - (~100)", 1012),
    ("(20 @ 60) ^ 2 / (15 + 5) + 5!", 200),
    ("(47 % 10) * 12 + 3 ^ 4 - (85#)", 152),
    ("-(34 + 16) * 2 + (~90) / 3", -130),
    ("2 ^ (3 + 2) * 15 - (58 % 12)", 470),
    ("(13 + 27) * (35 - 20) / 12 + (64#)", 60),
    ("75 - 3 * (14 + 6) ^ 2 / 100 + 4!", 87),
    ("17 * -4 + 150 / (2 + 3) ^ 2", -62),
    ("(11 + 12) * (13 - 4) - 15 * 7", 102),
    ("((16 + 14) * (16 - 14)) ^ 2 / 90 + (~12)", 28),
    ("((96 $ 85) & (73 @ 51)) - (~33)", 95),
    ("(5! / 24) ^ 2 + (99#) - 3 * 4", 31),
    ("(~-25) + 40 * (12 - 7)", 225),
    ("100 - 2 * (13 + 4 * (25 - 18))", 18),
    ("(45 / 4 + 3 * (17 - 12)) - 21", 5.25),
    ("(84 % 25) ^ 2 + (~16) * 3 - 7", 26),
    ("(90 @ 30) - (68 & 41) + (27#) * 5", 64),
    ("(3 + 4!) * (8 $ 5) - (2 ^ 5) / 4", 208),
]


@pytest.mark.parametrize("equation, expected", COMPLEX_INPUTS)
def test_complex_equations(equation: str, expected: float) -> None:
    calculator = Calculator()
    calculator.set_equation(equation)
    assert calculator.calculate() == pytest.approx(expected)


EDGE_CASE_ERRORS = [
    # Input errors
    ("asd", InputError),
    ("1.2.4 + 1", InputError),
    ("1e3", InputError),

    # Math errors
    ("1/0", MathError),
    ("0^-2", MathError),
    ("0^0", MathError),
    ("180!", MathError),
    ("4.6!", MathError),
    ("(-12)!", MathError),
    ("0/0", MathError),
    ("5%0", MathError),

    # Syntax errors, to see more about the checks refer to validator.py
    # Parenthesis check
    (")(", CustomSyntaxError),
    ("((2+3)", CustomSyntaxError),
    ("2+(3*(4+5)", CustomSyntaxError),
    ("(())", CustomSyntaxError),
    ("5*()", CustomSyntaxError),

    # Missing operator
    ("3(4)", CustomSyntaxError),
    ("(2)(3)", CustomSyntaxError),
    ("(2)3", CustomSyntaxError),
    ("5!(2)", CustomSyntaxError),
    ("5!~3", CustomSyntaxError),
    ("3~4", CustomSyntaxError),

    # Multiple binary operators
    ("3*/4", CustomSyntaxError),
    ("3^%2", CustomSyntaxError),
    ("8$&3", CustomSyntaxError),
    ("5@*2", CustomSyntaxError),

    # Missing left operand
    ("/3", CustomSyntaxError),
    ("^2", CustomSyntaxError),
    ("(*3)", CustomSyntaxError),
    ("2+(!)", CustomSyntaxError),
    ("5+!", CustomSyntaxError),
    ("(#)", CustomSyntaxError),
    ("2*#3", CustomSyntaxError),

    # Missing right operand
    ("(3+)", CustomSyntaxError),
    ("2+3-", CustomSyntaxError),
    ("5@", CustomSyntaxError),
    ("(5$)", CustomSyntaxError),
    ("(~)", CustomSyntaxError),
    ("2*~", CustomSyntaxError),

    # Unary minus checks
    ("-*3", CustomSyntaxError),
    ("-!", CustomSyntaxError),
    ("(-/2)", CustomSyntaxError),
    ("---~-2", CustomSyntaxError),

    # Tilde checks
    ("~(5)", CustomSyntaxError),
    ("~~5", CustomSyntaxError),
    ("~-(5)", CustomSyntaxError),
]


@pytest.mark.parametrize("equation, expected_error", EDGE_CASE_ERRORS)
def test_edge_case_errors(equation, expected_error) -> None:
    calculator = Calculator()
    with pytest.raises(expected_error):
        calculator.set_equation(equation)
        calculator.calculate()


EDGE_CASE_VALID = [
    ("360/12/3", 10),
    ("250-70-40", 140),
    ("25-8+6", 23),
    ("8*6/12", 4),
    ("180/9*2", 40),

    ("--11", 11),
    ("9--7", 16),
    ("9---7", 2),
    ("9-(-7)", 16),
    ("-(-12)", 12),
    ("-5^2", -25),
    ("(-5)^2", 25),
    ("4+-5^2", 29),
    ("5^-2", 0.04),

    ("0!", 1),
    ("1!", 1),
    ("3!!", 720),
    ("(4!)!", 620448401733239439360000),
    ("8!/7!", 8),
    ("~-3!", 6),

    ("~0!", 1),
    ("~6+9", 3),
    ("5+~6", -1),
    ("~6*4", -24),
    ("~-9", 9),
    ("5*~-6", 30),

    ("(((63)))", 63),
    ("((18+12)*(8-5))", 90),
    ("((((4+4)+4)+4)+4)", 20),
    ("((6))*((7))", 42),

    ("0^9", 0),
    ("9^0", 1),
    ("0/9", 0),
    ("0*168", 0),
    ("12/0.4", 30),
    ("0.6+0.7", 1.3),
]


@pytest.mark.parametrize("equation, expected", EDGE_CASE_VALID)
def test_valid_edge_cases(equation: str, expected: float) -> None:
    calculator = Calculator()
    calculator.set_equation(equation)
    assert calculator.calculate() == pytest.approx(expected)
