"""base class for all sorting algorithms.

Owner: Vincent. New algorithms inherit from SortingAlgorithm and implement
sort()"""


from __future__ import annotations

from abc import ABC, abstractmethod


class SortingAlgorithm(ABC):
    """Common interface: primary key = a product field, secondary key = the
    result of a logical expression (True before False)."""

    name: str = "abstract"

    @abstractmethod
    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        """Return a new sorted list; the input list stays unchanged."""

    def _sort_key(self, product, key: str, expression=None):
        """(field value, 0 if expression is true else false and 1)"""
        value = getattr(product, key)
        if expression is None: 
            return (value, 0)
        result = expression.evaluate(product)        
        if result: 
            return (value, 0)
        else:
            return (value, 1)
        
    def _comes_before(self, a, b, reverse):
        """Flipping to decending is not as easy due to the tiebreaker eg. besteller, which is why you cant simply flip"""
        a_val, a_rank = a
        b_val, b_rank = b
        if a_val != b_val: 
            if reverse: 
                return a_val > b_val
            return a_val < b_val
        return a_rank < b_rank