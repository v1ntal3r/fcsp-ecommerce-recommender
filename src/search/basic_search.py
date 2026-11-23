"""Simple searches, all written with loops (no built-in search).

Owner: Nare.
"""

from __future__ import annotations


def search_by_name(products: list, text: str) -> list:
    """Case-insensitive, partial matches on the product name."""
    raise NotImplementedError("search_by_name (Nare)")


def search_by_category(products: list, category: str) -> list:
    """All products in one category."""
    raise NotImplementedError("search_by_category (Nare)")


def filter_by_price(products: list, min_price: float, max_price: float) -> list:
    """Products with min_price <= price <= max_price."""
    raise NotImplementedError("filter_by_price (Nare)")
