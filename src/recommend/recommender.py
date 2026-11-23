"""Rule-based recommendations, reusing our own sorting, search and logic.

Owner: Danis. Do not use sorted(), list.sort() or max() on the whole list.
"""

from __future__ import annotations


class Recommender:
    """Recommends products from a ProductManager."""

    def __init__(self, manager) -> None:
        self._manager = manager

    def within_budget(self, budget: float, n: int) -> list:
        """The n best-rated products that cost at most the budget."""
        raise NotImplementedError("Recommender.within_budget (Danis)")

    def top_rated(self, n: int, min_rating: float) -> list:
        """The n best products above a minimum rating."""
        raise NotImplementedError("Recommender.top_rated (Danis)")

    def for_customer(self, customer, n: int) -> list:
        """Products from the customer's preferred categories that are recommended."""
        raise NotImplementedError("Recommender.for_customer (Danis)")
