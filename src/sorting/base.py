"""Abstract base class for all sorting algorithms.

Owner: Vincent. New algorithms inherit from SortingAlgorithm and implement
sort(); the GUI and the benchmark only use this interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class SortingAlgorithm(ABC):
    """Common interface: primary key = a product field, secondary key = the
    result of a logical expression (True before False)."""

    name: str = "abstract"

    @abstractmethod
    def sort(self, products: list, key: str, expression=None, reverse: bool = False) -> list:
        """Return a new sorted list; the input list stays unchanged."""
