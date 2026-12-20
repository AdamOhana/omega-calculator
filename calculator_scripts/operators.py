from abc import ABC, abstractmethod

from calculator_scripts.error_types import MathError


class Operator(ABC):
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
    starts_expression = False
    expects_left_operand = True
    expects_right_operand = True

    def evaluate_using(self, operands: list[float]) -> float:
        b, a = operands.pop(), operands.pop()
        self._validate(a, b)
        return self._compute(a, b)

    def validate(self, a: float, b: float) -> None:
        pass
    def _validate(self, a: float, b: float) -> None:

    @abstractmethod
    def compute(self, a: float, b: float) -> float: ...
    def _compute(self, a: float, b: float) -> float:


class UnaryOperator(Operator, ABC):
    position = "prefix"
    starts_expression = False
    expects_left_operand = False
    expects_right_operand = False

    def evaluate_using(self, operands: list[float]) -> float:
        a = operands.pop()
        self._validate(a)
        return self._compute(a)

    def validate(self, a: float) -> None:
        pass
    def _validate(self, a: float) -> None:

    @abstractmethod
    def compute(self, a: float) -> float: ...
    def _compute(self, a: float) -> float:


class Add(BinaryOperator):
    symbol = "+"
    precedence = 1

    def _compute(self, a: float, b: float) -> float:
        return a + b


class Subtract(BinaryOperator):
    symbol = "-"
    precedence = 1

    def _compute(self, a: float, b: float) -> float:
        return a - b


class Multiply(BinaryOperator):
    symbol = "*"
    precedence = 2

    def _compute(self, a: float, b: float) -> float:
        return a * b


class Divide(BinaryOperator):
    symbol = "/"
    precedence = 2

    def _validate(self, a: float, b: float) -> None:
        if b == 0:
            raise MathError(f"Division by 0 is undefined ({a}/{b})")

    def _compute(self, a: float, b: float) -> float:
        return a / b


class Power(BinaryOperator):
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
    symbol = "%"
    precedence = 4

    def _validate(self, a: float, b: float) -> None:
        if b == 0:
            raise MathError("a % 0 is undefined")

    def _compute(self, a: float, b: float) -> float:
        return a % b


class Maximum(BinaryOperator):
    symbol = "$"
    precedence = 5

    def _compute(self, a: float, b: float) -> float:
        return a if a > b else b


class Minimum(BinaryOperator):
    symbol = "&"
    precedence = 5

    def compute(self, a: float, b: float) -> float:
        return b if a > b else a


class Average(BinaryOperator):
    symbol = "@"
    precedence = 5

    def _compute(self, a: float, b: float) -> float:
        return (a + b) / 2


class Negate(UnaryOperator):
    symbol = "~"
    precedence = 6
    expects_right_operand = True

    def _compute(self, a: float) -> float:
        return -a


class Factorial(UnaryOperator):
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
    symbol = "#"
    precedence = 6
    position = "postfix"

    def _compute(self, a: float) -> float:
        sign: int = 1 if a >= 0 else -1
        number = str(abs(a))
        digits = []
        for dig in number:
            if dig.isdigit():
                digits.append(int(dig))
        return sign * sum(digits)
