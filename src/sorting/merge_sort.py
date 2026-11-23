"""MergeSort (recursion-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm


class MergeSort(SortingAlgorithm):
    """MergeSort on the product list, two-level key."""

    name = "MergeSort"

    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        raise NotImplementedError("MergeSort.sort (Vincent)")
