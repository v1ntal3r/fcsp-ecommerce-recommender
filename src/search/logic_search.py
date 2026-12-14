"""Searches driven by logical expressions, plus binary search.

Owner: Vincent.
"""

from __future__ import annotations


def logical_search(products: list, expression) -> list:
    """search products which folloe the expression, each product is evaluated"""
    matches = []
    for product in products: 
        if expression.evaluate(product): # from expression return true or false
            matches.append(product)
    return matches


def binary_search(sorted_products: list, key: str, target):
    """Find a product by a numeric field in a list sorted by that field."""
    
