"""Tests for the logic engine (tokenizer, parser, truth tables, equivalence).

Run:  python3 -m pytest tests/test_logic.py -v
"""

from types import SimpleNamespace

import pytest

from src.logic.expression import LogicExpression

# Stand-in product: P, Q, S are True; R, T are False
PRODUCT = SimpleNamespace(price=30, rating=4.5, discount=10,
                          is_bestseller=True, review_count=500)


def count_true(text):
    """How many of the 32 truth-table rows are True."""
    table = LogicExpression(text).truth_table()
    return sum(1 for values, result in table if result)


@pytest.mark.parametrize("text, expected", [
    ("P", True),
    ("R", False),
    ("P and not R", True),
    ("R -> T", True),
    ("S <-> T", False),
])
def test_evaluate(text, expected):
    assert LogicExpression(text).evaluate(PRODUCT) == expected


def test_truth_table_has_32_rows():
    assert len(LogicExpression("P").truth_table()) == 32


@pytest.mark.parametrize("text, expected", [
    ("P ∧ ¬Q", 8),
    ("P → Q", 24),
    ("S ↔ T", 16),
    ("P ∨ ¬P", 32),   # tautology
    ("P ∧ ¬P", 0),    # contradiction
])
def test_truth_table_true_count(text, expected):
    assert count_true(text) == expected


@pytest.mark.parametrize("left, right, expected", [
    ("¬(P ∧ Q)", "¬P ∨ ¬Q", True),   # De Morgan
    ("P → Q", "¬P ∨ Q", True),
    ("P → Q", "Q → P", False),
])
def test_is_equivalent(left, right, expected):
    assert LogicExpression(left).is_equivalent(LogicExpression(right)) == expected


@pytest.mark.parametrize("text", [
    "", "P Q", "(P", "P)", "P ∧", "∧ P", "()", "¬", "PandQ", "X", "P & Q",
])
def test_invalid_expression_raises(text):
    with pytest.raises(ValueError):
        LogicExpression(text)
