from calculator_scripts.calculator import Calculator

if __name__ == '__main__':
    calc = Calculator()

    print("Enter 'DONE' to exit")
    while True:
        try:
            equation: str = input("Enter equation: ")
            if equation.upper() == "DONE":
                break
            calc.set_equation(equation)
            print("Result:", calc.calculate())

        except Exception as e:
            print("Error:", e)
