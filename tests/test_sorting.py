"""Tests for InsertionSort, MergeSort and QuickSort.

Run:  python3 -m pytest tests/test_sorting.py -v
"""

import pytest

from src.sorting.insertion_sort import InsertionSort
from src.sorting.merge_sort import MergeSort
from src.sorting.quick_sort import QuickSort


class FakeProduct:
    """Stand-in for Product: sorting only needs getattr(product, key)."""

    def __init__(self, name, price, is_bestseller=False):
        self.name = name
        self.price = price
        self.is_bestseller = is_bestseller


class BestsellerExpression:
    """Stand-in for LogicExpression: only evaluate() is called by _sort_key."""

    def evaluate(self, product):
        return product.is_bestseller


def names(products):
    return [p.name for p in products]


def sample():
    # a 3, b 1, c 3 (bestseller), d 2, e 1 (bestseller)
    return [FakeProduct("a", 3), FakeProduct("b", 1), FakeProduct("c", 3, True),
            FakeProduct("d", 2), FakeProduct("e", 1, True)]


# Every test below runs once per algorithm
@pytest.fixture(params=[InsertionSort, MergeSort, QuickSort])
def algo(request):
    return request.param()


def test_empty_list(algo):
    assert algo.sort([], "price") == []


def test_one_item(algo):
    assert names(algo.sort([FakeProduct("a", 5)], "price")) == ["a"]


def test_reverse_order_input(algo):
    products = [FakeProduct("c", 3), FakeProduct("b", 2), FakeProduct("a", 1)]
    assert names(algo.sort(products, "price")) == ["a", "b", "c"]


def test_ties_keep_input_order(algo):
    assert names(algo.sort(sample(), "price")) == ["b", "e", "d", "a", "c"]


def test_descending(algo):
    assert names(algo.sort(sample(), "price", reverse=True)) == ["a", "c", "d", "b", "e"]


def test_logic_tie_breaker(algo):
    result = algo.sort(sample(), "price", BestsellerExpression())
    assert names(result) == ["e", "b", "d", "c", "a"]


def test_descending_keeps_true_first(algo):
    result = algo.sort(sample(), "price", BestsellerExpression(), reverse=True)
    assert names(result) == ["c", "a", "d", "e", "b"]


def test_input_not_changed(algo):
    products = sample()
    before = names(products)
    algo.sort(products, "price")
    assert names(products) == before
