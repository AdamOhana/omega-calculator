from abc import ABC, abstractmethod


class Operator(ABC):
    symbol: str
    precedence: int
    arity: int                 # 1 or 2

    @abstractmethod
    def compute(self, *args): ...

