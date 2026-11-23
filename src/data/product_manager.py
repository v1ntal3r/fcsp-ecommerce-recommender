"""Holds the list of products and everything that loads, changes or saves it.

Owners: Vincent (load_csv), Arris (add, delete, edit, save).
"""

from __future__ import annotations

from src.models.product import Product


class ProductManager:
    """Keeps all products as a list plus a dict from product_id to Product."""

    def __init__(self) -> None:
        self._products: list[Product] = []
        self._by_id: dict[str, Product] = {}

    def load_csv(self, path: str) -> None:
        """Read data/products.csv with Pandas into Product objects. (Vincent)"""
        raise NotImplementedError("ProductManager.load_csv (Vincent)")

    def save_csv(self, path: str, products: list[Product] | None = None) -> None:
        """Write all products, or the given filtered list, to a CSV file. (Arris)"""
        raise NotImplementedError("ProductManager.save_csv (Arris)")

    def add_product(self, product: Product) -> None:
        """Add a product; refuse a duplicate product_id. (Arris)"""
        raise NotImplementedError("ProductManager.add_product (Arris)")

    def delete_product(self, product_id: str) -> bool:
        """Delete by id; return False instead of crashing on an unknown id. (Arris)"""
        raise NotImplementedError("ProductManager.delete_product (Arris)")

    def edit_product(self, product_id: str, **changes) -> None:
        """Change allowed fields only, validating the new values. (Arris)"""
        raise NotImplementedError("ProductManager.edit_product (Arris)")

    def get_all(self) -> list[Product]:
        """Return the product list."""
        return self._products

    def get_by_id(self, product_id: str) -> Product | None:
        """Return the product with this id, or None."""
        return self._by_id.get(product_id)
