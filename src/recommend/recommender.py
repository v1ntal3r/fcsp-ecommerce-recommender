"""Rule-based recommendations, reusing our own sorting, search and logic.

Owner: Danis. Do not use sorted(), list.sort() or max() on the whole list.
"""

from __future__ import annotations
from src.sorting.merge_sort import MergeSort

class Recommender:
    """Recommends products from a ProductManager."""

    def __init__(self, manager) -> None:
        self._manager = manager

    def within_budget(self, budget: float, n: int) -> list:
        """The n best-rated products that cost at most the budget."""
        products = self._manager.get_all()
        affordable_products = []
        for product in products:
            if product.price <= budget:
                affordable_products.append(product)
        sorter = MergeSort()
        ranked_products = sorter.sort(affordable_products, key="rating", reverse=True)
        return ranked_products[:n]

    def top_rated(self, n: int, min_rating: float) -> list:
        """The n best products above a minimum rating."""
        products = self._manager.get_all()
        top_products = []
        for product in products:
            if product.rating >= min_rating:
                top_products.append(product)
        sorter = MergeSort()
        toprated_products = sorter.sort(top_products, key="rating", reverse=True)
        return toprated_products[:n]


    def for_customer(self, customer, n: int) -> list:
        """Products from the customer's preferred categories that are recommended."""
        raise NotImplementedError("Recommender.for_customer (Danis)")
