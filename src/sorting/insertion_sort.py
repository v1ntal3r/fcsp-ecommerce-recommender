"""InsertionSort (loop-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm


class InsertionSort(SortingAlgorithm):
    """InsertionSort on the product list, two-level key."""

    name = "InsertionSort"

    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        raise NotImplementedError("InsertionSort.sort (Vincent)")
