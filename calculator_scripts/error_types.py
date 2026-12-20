"""Custom Error types for the different calculator scripts.

    All error types inherit the general CalculatorError class.
"""

class CalculatorError(Exception):
    """Generic Calculator Error class.

    Serves as a base class for all other calculator error types.
    """


class InputError(CalculatorError):
    """Raised when the users input is invalid.

    E.G: empty string, illegal characters.
    """


class CustomSyntaxError(CalculatorError):
    """Raised when the user's inputs syntax is invalid.

    E.G: 1++2, !5.
    """


class MathError(CalculatorError):
    """Raised when an undefined or not supported math calculation is attempted.

    E.G: 1/0, 0^0.
    """


class InternalError(CalculatorError):
    """Raised when some invariant fails.

    E.G: a unary minus gets classified as a sign minus by accident.
    """
