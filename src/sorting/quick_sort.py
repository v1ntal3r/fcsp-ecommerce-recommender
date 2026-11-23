"""QuickSort (recursion-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm


class QuickSort(SortingAlgorithm):
    """QuickSort on the product list, two-level key."""

    name = "QuickSort"

    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        raise NotImplementedError("QuickSort.sort (Vincent)")
