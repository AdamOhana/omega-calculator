from calculator_scripts.calculator import Calculator

calc = Calculator()
try:
    calc.set_equation("3++4")
    print(calc.calculate())

except Exception as e:
    print(e)
