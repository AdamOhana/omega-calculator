from operators import Operator, UnaryOperator, BinaryOperator, UnaryMinus
from input_processing import (
    Token, NumberToken, OperatorToken,
    OpenParenToken, CloseParenToken
)
from error_types import CustomSyntaxError, InputError, InternalError


class Validator:
    equation: list[Token]

    def __init__(self, operator_table: dict[str, Operator]):
        self.legal_set: set[str] = set(operator_table)

    def validate(self, equation: list[Token]) -> None:
        self.equation = equation

    def _parentheses_check(self) -> None:
        open_positions: list[int] = []
        n = len(self.equation)

        for i, token in enumerate(self.equation):
            if isinstance(token, OpenParenToken):
                open_positions.append(i)
                if i + 1 < n and isinstance(self.equation[i + 1], CloseParenToken):
                    raise CustomSyntaxError(f"Empty parentheses '()' at {i}")

            elif isinstance(token, CloseParenToken):
                if not open_positions:
                    raise CustomSyntaxError(f"Unmatched ')' with no opening '(' at {i}")
                open_positions.pop()

        if open_positions:
            raise CustomSyntaxError(f"Unclosed '(' with no matching ')' at {open_positions[-1]}")

    def _missing_operator_check(self) -> None:
        expecting_operand = True
        for i, token in enumerate(self.equation):
            match token:
                case NumberToken():
                    if not expecting_operand:
                        raise CustomSyntaxError(f"Missing operator before {token.value} at {i}")
                    expecting_operand = False
                case OperatorToken():
                    op = token.operator
                    if isinstance(op, UnaryOperator):
                        continue
                    expecting_operand = True
                case OpenParenToken():
                    if not expecting_operand:
                        raise CustomSyntaxError(f"Missing operator before '(' at {i}")
                    expecting_operand = True
                case CloseParenToken():
                    expecting_operand = False

    def _multiple_bin_operator_check(self) -> None:
        seen_bin_operator = False
        bin_operator = None
        for i, token in enumerate(self.equation):
            if not isinstance(token, OperatorToken):
                seen_bin_operator = False
                continue
            op = token.operator
            if isinstance(op, BinaryOperator):
                if seen_bin_operator:
                    raise CustomSyntaxError(f"Two binary operators '{bin_operator}', '{op}' without a seperator at {i}")
                else:
                    seen_bin_operator = True
                    bin_operator = op

    def _missing_left_operand_check(self) -> None:
        for i, token in enumerate(self.equation):
            if not self._needs_left_operand(token):
                continue
            if i == 0 or self.equation[i - 1].expects_operand_after:
                prev = self.equation[i - 1] if i > 0 else "start"
                raise CustomSyntaxError(f"'{token}' at {i} has no left operand (after '{prev}') at {i}")

    @staticmethod
    def _needs_left_operand(token: Token) -> bool:
        if not isinstance(token, OperatorToken):
            return False
        op = token.operator
        return isinstance(op, BinaryOperator) or (
                isinstance(op, UnaryOperator) and op.position == "postfix"
        )

    def _missing_right_operand_check(self) -> None:
        for i, token in enumerate(self.equation):
            if not token.expects_operand_after:
                continue
            if isinstance(token, OpenParenToken):
                continue
            nxt = self.equation[i + 1] if i + 1 < len(self.equation) else None
            if nxt is None or isinstance(nxt, CloseParenToken):
                where = "end of expression" if nxt is None else "')'"
                raise CustomSyntaxError(f"'{token}' at {i} has no right operand (before {where})")

    def _unary_minus_invariant_check(self) -> None:
        # Runs after the missing operand checks
        n = len(self.equation)
        for i, token in enumerate(self.equation):
            if i == 0 or not self._has_operator(token, UnaryMinus):
                continue
            if i == n - 1:
                raise InternalError(f"'{token}' at {i} cannot end an equation")

            prev = self.equation[i - 1]
            if not prev.starts_expression:
                raise InternalError(f"'{token}' at {i} is not at the start of an expression")

            nxt = self.equation[i + 1]
            if not nxt.starts_expression and not isinstance(nxt, NumberToken):
                raise InternalError(
                    f"'{token}' at {i} must be followed by a number, '(' or another unary minus"
                )


    @staticmethod
    def _has_operator(token: Token, operator_type: type) -> bool:
        if not isinstance(token, OperatorToken):
            return False
        if not isinstance(token.operator, operator_type):
            return False
        return True