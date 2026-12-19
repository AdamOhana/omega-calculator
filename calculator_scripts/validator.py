from calculator_scripts.operators import Operator, UnaryOperator, BinaryOperator, UnaryMinus, SignMinus, Negate
from calculator_scripts.input_processing import (
    Token, NumberToken, OperatorToken,
    OpenParenToken, CloseParenToken
)
from calculator_scripts.error_types import CustomSyntaxError, InternalError


class Validator:
    equation: list[Token]

    def __init__(self, operator_table: dict[str, Operator]):
        self.legal_set: set[str] = set(operator_table)
        self._checks = [
            self._parentheses_check,
            self._missing_operator_check,
            self._multiple_bin_operator_check,
            self._missing_left_operand_check,
            self._missing_right_operand_check,
            self._unary_minus_invariant_check,
            self._unary_minus_legal_check,
            self._verify_tilde_check
        ]

    def validate(self, equation: list[Token]) -> None:
        self.equation = equation
        for check in self._checks:
            check()


    def _parentheses_check(self) -> None:
        open_positions: list[int] = []
        n = len(self.equation)

        for i, token in enumerate(self.equation):
            if isinstance(token, OpenParenToken):
                open_positions.append(i)
                if i + 1 < n and isinstance(self.equation[i + 1], CloseParenToken):
                    raise CustomSyntaxError(f"Empty parentheses '()' at position {i}")

            elif isinstance(token, CloseParenToken):
                if not open_positions:
                    raise CustomSyntaxError(f"Unmatched ')' with no opening '(' at position {i}")
                open_positions.pop()

        if open_positions:
            raise CustomSyntaxError(f"Unclosed '(' with no matching ')' at position {open_positions[-1]}")

    def _missing_operator_check(self) -> None:
        expecting_operand = True
        for i, token in enumerate(self.equation):
            match token:
                case NumberToken():
                    if not expecting_operand:
                        raise CustomSyntaxError(f"Missing operator before {token.value} at position {i}")
                case OpenParenToken():
                    if not expecting_operand:
                        raise CustomSyntaxError(f"Missing operator before '(' at position {i}")
                case OperatorToken():
                    if self._is_prefix(token.operator) and not expecting_operand:
                        raise CustomSyntaxError(f"Missing operator before '{token}' at position {i}")

            expecting_operand = token.expects_right_operand

    @staticmethod
    def _is_prefix(op: Operator) -> bool:
        return isinstance(op, UnaryOperator) and op.position == "prefix"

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
                    raise CustomSyntaxError(f"Two binary operators '{bin_operator}', '{op}' without a separator (The second one is at position {i})")
                else:
                    seen_bin_operator = True
                    bin_operator = op

    def _missing_left_operand_check(self) -> None:
        for i, token in enumerate(self.equation):
            if not token.expects_left_operand:
                continue
            if i == 0 or self.equation[i - 1].expects_right_operand:
                prev = self.equation[i - 1] if i > 0 else "start"
                raise CustomSyntaxError(f"'{token}' at position {i} has no left operand (after '{prev}')")



    def _missing_right_operand_check(self) -> None:
        for i, token in enumerate(self.equation):
            if not token.expects_right_operand:
                continue
            if isinstance(token, OpenParenToken):
                continue
            nxt = self.equation[i + 1] if i + 1 < len(self.equation) else None
            if nxt is None or isinstance(nxt, CloseParenToken):
                where = "end of expression" if nxt is None else "')'"
                raise CustomSyntaxError(f"'{token}' at position {i} has no right operand (before {where})")

    def _unary_minus_invariant_check(self) -> None:
        # Runs after the missing operand checks
        n = len(self.equation)
        for i, token in enumerate(self.equation):
            if i == 0 or not self._has_operator(token, UnaryMinus):
                continue
            if i == n - 1:
                raise InternalError(f"'{token}' at position {i} cannot end an equation")

            prev = self.equation[i - 1]
            if not prev.starts_expression:
                raise InternalError(f"'{token}' at position {i} is not at the start of an expression")

            nxt = self.equation[i + 1]
            if not nxt.starts_expression and not isinstance(nxt, NumberToken):
                raise InternalError(
                    f"'{token}' at position {i} must be followed by a number, '(' or another unary minus"
                )


    @staticmethod
    def _has_operator(token: Token, operator_type: type) -> bool:
        if not isinstance(token, OperatorToken):
            return False
        if not isinstance(token.operator, operator_type):
            return False
        return True

    def _unary_minus_legal_check(self) -> None:
        n = len(self.equation)
        for i, token in enumerate(self.equation):
            if i == n - 1: break
            if not Validator._has_operator(token, UnaryMinus): continue
            nxt = self.equation[i + 1]
            if not nxt.starts_expression and not isinstance(nxt, NumberToken):
                raise InternalError(
                    f"'{token}' at position {i} must be followed by a number, '(' or another unary minus"
                )

    def _verify_tilde_check(self) -> None:
        last_tilde_at = None
        for i, token in enumerate(self.equation):
            if last_tilde_at is not None and not (isinstance(token, NumberToken) or Validator._has_operator(token, SignMinus)):
                raise CustomSyntaxError(f"Tilde '~' at position {last_tilde_at} must be followed by a number or a SignMinus of some number")
            if Validator._has_operator(token, Negate):
                last_tilde_at = i
            if isinstance(token, NumberToken):
                last_tilde_at = None