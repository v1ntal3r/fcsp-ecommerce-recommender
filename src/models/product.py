"""Product model.

Owner: Arris. Attribute names and types are fixed in the group doc
(section 6), because sorting, search and recommendations depend on them.
"""


class Product:
    """One product from data/products.csv.

    Attributes (see group doc, section 6):
        product_id (str), name (str), category (str), price (float, EUR),
        list_price (float, EUR), discount (float, percent), rating (float, 0-5),
        review_count (int), is_bestseller (bool), stock (int)
    """

    def __init__(self, product_id: str, name: str, category: str, price: float,
                 list_price: float, discount: float, rating: float,
                 review_count: int, is_bestseller: bool, stock: int) -> None:
        # TODO (Arris): store the values as private attributes, validate them
        # (price >= 0, 0 <= rating <= 5, stock is a whole number) and raise
        # ValueError with a clear message for invalid values.
        raise NotImplementedError("Product.__init__ (Arris)")

    def __str__(self) -> str:
        """Readable one-line description for lists and the GUI."""
        raise NotImplementedError("Product.__str__ (Arris)")

    def to_row(self) -> list:
        """Values in CSV column order, for save_csv()."""
        raise NotImplementedError("Product.to_row (Arris)")
