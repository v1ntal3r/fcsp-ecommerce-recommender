"""QuickSort (recursion-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm
import random
SEED = 25112026 # start date of the programm

class QuickSort(SortingAlgorithm):
    """QuickSort on the product list, two-level key."""

    name = "QuickSort"
    def sort(self, products, key, expression=None, reverse=False):
        rng = random.Random(SEED)
        return self._quicksort(products, key, expression, reverse, rng)

    
    def _quicksort(self, products: list, key: str, expression, reverse, rng) -> list:
        if len(products) > 1:
            pivot = rng.choice(products)
            same, larger, smaller = [], [], []
            pivot_key = self._sort_key(pivot, key, expression)
            for product in products:
                product_key = self._sort_key(product, key, expression)
                if self._comes_before(product_key, pivot_key, reverse):
                    smaller.append(product)
                elif self._comes_before(pivot_key, product_key, reverse):
                    larger.append(product)
                else: 
                    same.append(product)
            smaller_sorted = self._quicksort(smaller, key, expression, reverse, rng)
            larger_sorted = self._quicksort(larger, key, expression, reverse, rng)
            results = []
            results.extend(smaller_sorted)
            results.extend(same)
            results.extend(larger_sorted)
            return results
        else:
            return products.copy()