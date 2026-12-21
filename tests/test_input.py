import pytest

from calculator_scripts.calculator import Calculator
from calculator_scripts.error_types import CustomSyntaxError, InputError, CalculatorError, MathError

ERROR_INPUTS = [
    ("", InputError),
    ("          ", InputError),
    ("12 a 4", InputError),
    ("3+*5", CustomSyntaxError),
    ("90 + ", CustomSyntaxError),
    ("3/0", MathError),
]

@pytest.mark.parametrize(
    "equation, expected_error", ERROR_INPUTS
)
def test_errors(equation, expected_error) -> None:
    calculator = Calculator()
    with pytest.raises(expected_error):
        calculator.set_equation(equation)
        calculator.calculate()