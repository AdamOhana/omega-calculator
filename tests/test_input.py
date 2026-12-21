import pytest

from calculator_scripts.calculator import Calculator
from calculator_scripts.error_types import CustomSyntaxError, InputError, MathError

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