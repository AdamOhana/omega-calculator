class CalculatorError(Exception):
    pass


class InputError(CalculatorError):
    pass


class CustomSyntaxError(CalculatorError):
    pass


class MathError(CalculatorError):
    pass


class InternalError(CalculatorError):
    pass
