"""main loop: a command line loop for the calculator."""

from calculator_scripts.calculator import Calculator
from calculator_scripts.error_types import CalculatorError

if __name__ == "__main__":
    calc = Calculator()

    print("Enter 'DONE' to exit")
    print("NOTE: whitespace is stripped: 3 4 -> 34")
    while True:
        try:
            equation: str = input("Enter equation: ")
            if equation.upper() == "DONE":
                break
            calc.set_equation(equation)
            print("Result:", calc.calculate())
        except CalculatorError as e:
            print("Error:", e)
