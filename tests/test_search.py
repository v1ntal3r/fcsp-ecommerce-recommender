"""Tests for logical_search and binary_search.

Run:  python3 -m pytest tests/test_search.py -v
"""

from types import SimpleNamespace

import pytest

from src.search.logic_search import binary_search, logical_search

PRICES = [5, 10, 15, 20, 25, 30, 35]


def products(prices):
    """Stand-in products: binary_search only needs getattr(product, key)."""
    return [SimpleNamespace(name=f"p{price}", price=price) for price in prices]


# ---------- binary_search ----------

@pytest.mark.parametrize("target", PRICES)
def test_finds_every_price(target):
    result = binary_search(products(PRICES), "price", target)
    assert result is not None
    assert result.price == target


def test_returns_the_product_not_the_value():
    result = binary_search(products(PRICES), "price", 20)
    assert result.name == "p20"


@pytest.mark.parametrize("target", [4, 31, 36])
def test_missing_target_returns_none(target):
    # below the smallest, between two values, above the largest
    assert binary_search(products(PRICES), "price", target) is None


def test_empty_list_returns_none():
    assert binary_search([], "price", 5) is None


def test_one_product():
    items = products([5])
    assert binary_search(items, "price", 5).price == 5
    assert binary_search(items, "price", 6) is None


def test_two_products():
    items = products([5, 9])
    assert binary_search(items, "price", 5).price == 5
    assert binary_search(items, "price", 9).price == 9
    assert binary_search(items, "price", 7) is None


def test_duplicates_return_some_match():
    # returns *a* product with that price, not necessarily the first one
    result = binary_search(products([9.99, 9.99, 9.99, 9.99, 20]), "price", 9.99)
    assert result.price == 9.99


def test_other_key():
    items = [SimpleNamespace(rating=r) for r in [1.0, 2.5, 3.0, 4.5, 5.0]]
    assert binary_search(items, "rating", 4.5).rating == 4.5


def test_does_not_change_the_list():
    items = products(PRICES)
    before = list(items)
    binary_search(items, "price", 30)
    assert items == before


class CheapExpression:
    """Stand-in for LogicExpression: only evaluate() is called."""

    def evaluate(self, product):
        return product.price < 20


def test_logical_search_keeps_matches_in_order():
    result = logical_search(products(PRICES), CheapExpression())
    assert [p.price for p in result] == [5, 10, 15]


def test_logical_search_empty_list():
    assert logical_search([], CheapExpression()) == []
