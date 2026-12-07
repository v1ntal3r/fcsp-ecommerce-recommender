"""InsertionSort (loop-based).

Owner: Vincent.
"""

from src.sorting.base import SortingAlgorithm


class InsertionSort(SortingAlgorithm):
    """InsertionSort on the product list, two-level key."""

    name = "InsertionSort"

    def sort(self, products: list, key: str, expression=None, reverse: bool = False): #list
        """Rethr s a new list sorted by field balue and logicla rank, input not touched"""
        result = products.copy()
        for i in range(1, len(products)): 
            current = result[i]
            current_key = self._sort_key(current, key, expression)
            j = i - 1
            while j >= 0 and self._comes_before(current_key, self._sort_key(result[j], key, expression), reverse):
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
        return result

    
                