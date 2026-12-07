"""MergeSort (recursion-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm


class MergeSort(SortingAlgorithm):
    """MergeSort on the product list, two-level key."""

    name = "MergeSort"

    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        n = len(products)
        if n > 1: 
            split = n // 2
            left = self.sort(products[:split], key, expression, reverse)
            right = self.sort(products[split:], key, expression, reverse)
            i_right = 0
            i_left = 0
            results = []
            while len(left) > i_left and len(right) > i_right:
                left_key = self._sort_key(left[i_left], key, expression)
                right_key = self._sort_key(right[i_right], key, expression)
                if self._comes_before(right_key, left_key, reverse): 
                    results.append(right[i_right])
                    i_right += 1
                else: 
                    results.append(left[i_left])
                    i_left += 1
            if len(left) == i_left:
                results.extend(right[i_right:])
            if len(right) == i_right: 
                results.extend(left[i_left:])
            return results
        else: 
            return products.copy()