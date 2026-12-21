"""Operator classes for the calculator.

Every operator inherits the base Operator class.
"""

from abc import ABC, abstractmethod

from calculator_scripts.error_types import MathError


class Operator(ABC):
    """Abstract base class for all operators.

    Attributes:
        symbol: The char representing the operator.
        precedence: The integer representing the precedence of the operator.
        arity: Represents how many operands are required for the operator.
        starts_expression: True if the operator can start a new expression.
        expects_left_operand: True if the operator expects an operand before.
        expects_right_operand: True if the operator expects an operand after.
    """

    symbol: str
    precedence: int
    arity: int  # 1 or 2
    starts_expression: bool
    expects_left_operand: bool
    expects_right_operand: bool

    def __str__(self) -> str:
        return self.symbol

    def __repr__(self) -> str:
        return self.symbol


class BinaryOperator(Operator, ABC):
    """Abstract base class for all binary operators."""

    starts_expression = False
    expects_left_operand = True
    expects_right_operand = True

    def evaluate_using(self, operands: list[float]) -> float:
        """Evaluate the 2 top operands in the stack using a binary operator.

        The operands stack is modified in place.
        """
        b, a = operands.pop(), operands.pop()
        self._validate(a, b)
        return self._compute(a, b)

    def _validate(self, a: float, b: float) -> None:
        """Check the operands before computing, override to raise MathError."""

    @abstractmethod
    def _compute(self, a: float, b: float) -> float:
        """Return the result of applying the operator on a and b."""


class UnaryOperator(Operator, ABC):
    """Abstract base class for all unary operators.

    Attributes:
        position: Where the operator sits relative to its operand.
            Either "prefix" or "postfix"
    """

    position = "prefix"
    starts_expression = False
    expects_left_operand = False
    expects_right_operand = False

    def evaluate_using(self, operands: list[float]) -> float:
        """Evaluate the top operand in the stack using a unary operator.

        The operands stack is modified in place.
        """
        a = operands.pop()
        self._validate(a)
        return self._compute(a)

    def _validate(self, a: float) -> None:
        """Check the operands before computing, override to raise MathError."""

    @abstractmethod
    def _compute(self, a: float) -> float:
        """Return the result of applying the operator on a."""


class Add(BinaryOperator):
    """The addition operator."""

    symbol = "+"
    precedence = 1

    def _compute(self, a: float, b: float) -> float:
        return a + b


class Subtract(BinaryOperator):
    """The subtraction operator (binary)."""

    symbol = "-"
    precedence = 1

    def _compute(self, a: float, b: float) -> float:
        return a - b


class Multiply(BinaryOperator):
    """The multiplication operator."""

    symbol = "*"
    precedence = 2

    def _compute(self, a: float, b: float) -> float:
        return a * b


class Divide(BinaryOperator):
    """The division operator.

    Raises MathError on division by zero.
    """

    symbol = "/"
    precedence = 2

    def _validate(self, a: float, b: float) -> None:
        if b == 0:
            raise MathError(f"Division by 0 is undefined ({a}/{b})")

    def _compute(self, a: float, b: float) -> float:
        return a / b


class Power(BinaryOperator):
    """The power operator.

    Raises MathError for 0^0 and for 0 raised to a negative power
    """

    symbol = "^"
    precedence = 3

    def _validate(self, a: float, b: float) -> None:
        if a == b == 0:
            raise MathError("0^0 is undefined")
        if a == 0 and b < 0:
            raise MathError("0^neg is undefined")

    def _compute(self, a: float, b: float) -> float:
        return pow(a, b)


class Modulo(BinaryOperator):
    """The modulo operator.

    Raises MathError on modulo 0.
    """

    symbol = "%"
    precedence = 4

    def _validate(self, a: float, b: float) -> None:
        if b == 0:
            raise MathError("a % 0 is undefined")

    def _compute(self, a: float, b: float) -> float:
        return a % b


class Maximum(BinaryOperator):
    """The maximum operator."""

    symbol = "$"
    precedence = 5

    def _compute(self, a: float, b: float) -> float:
        return a if a > b else b


class Minimum(BinaryOperator):
    """The minimum operator."""

    symbol = "&"
    precedence = 5

    def _compute(self, a: float, b: float) -> float:
        return b if a > b else a


class Average(BinaryOperator):
    """The average operator."""

    symbol = "@"
    precedence = 5

    def _compute(self, a: float, b: float) -> float:
        return (a + b) / 2


class Negate(UnaryOperator):
    """The negate operator.

    Only one negate operator is allowed per operand
    """

    symbol = "~"
    precedence = 6
    expects_right_operand = True

    def _compute(self, a: float) -> float:
        return -a


class Factorial(UnaryOperator):
    """The factorial operator.

    Raises MathError on:
        Factorial of a negative number.
        Factorial of a noninteger.
        Factorial whose result might trigger OverflowError
    """

    symbol = "!"
    precedence = 6
    position = "postfix"
    expects_left_operand = True
    MAX_ARGUMENT = 170  # Largest n whose n! fits in a float.

    def _validate(self, a: float) -> None:
        if a < 0:
            raise MathError("factorial of a negative number is undefined")
        if not float(a).is_integer():
            raise MathError("factorial of a non-integer is undefined")
        if a > self.MAX_ARGUMENT:
            raise MathError("factorial argument too large")

    def _compute(self, a: float) -> float:
        fact = 1
        for i in range(1, int(a) + 1):
            fact *= i
        return float(fact)


class UnaryMinus(UnaryOperator):
    """The unary minus operator (unary).

    Can only appear at the start of an equation, an expression,
    or following another unary minus.
    """

    symbol = "-"
    precedence = 1
    starts_expression = True
    expects_right_operand = True

    def _compute(self, a: float) -> float:
        return -a

    def __str__(self) -> str:
        return "-unary"

    def __repr__(self) -> str:
        return "-unary"


class SignMinus(UnaryOperator):
    """The sign minus operator (unary).

    Can only appear after another operator and before an operand/expression.
    Bounds itself to the operand, therefore has a high precedence.
    """

    symbol = "-"
    precedence = 100
    expects_right_operand = True

    def _compute(self, a: float) -> float:
        return -a

    def __str__(self) -> str:
        return "-sign"

    def __repr__(self) -> str:
        return "-sign"


class Sum(UnaryOperator):
    """The Sum operator (unary).

    Returns the sum of digits in an operand.
    """

    symbol = "#"
    precedence = 6
    position = "postfix"
    expects_left_operand = True

    def _compute(self, a: float) -> float:
        sign: int = 1 if a >= 0 else -1
        number = str(abs(a))
        digits = []
        for dig in number:
            if dig.isdigit():
                digits.append(int(dig))
        return sign * sum(digits)
