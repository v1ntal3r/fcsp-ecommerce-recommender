"""Logical expressions over the product variables P, Q, R, S, T.

Owner: Vincent. Operators: ∧ ∨ ¬ → ↔ (also: and, or, not, ->, <->).
Variables (group doc, section 4):
    P = price < 50 EUR, Q = rating >= 4.0, R = discount >= 20 %,
    S = is_bestseller, T = review_count >= 1,000
"""

from __future__ import annotations


class LogicExpression:
    """A parsed expression such as (P ∧ Q) → ¬R."""

    def __init__(self, text: str) -> None:
        raise NotImplementedError("LogicExpression.__init__ (Vincent)")

    def evaluate(self, product) -> bool:
        """Truth value of the expression for one product."""
        raise NotImplementedError("LogicExpression.evaluate (Vincent)")

    def truth_table(self) -> list[tuple[dict, bool]]:
        """Every combination of the variables with the result."""
        raise NotImplementedError("LogicExpression.truth_table (Vincent)")

    def is_equivalent(self, other: LogicExpression) -> bool:
        """True if both expressions agree on every row."""
        raise NotImplementedError("LogicExpression.is_equivalent (Vincent)")
