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
    low = 0
    high = len(sorted_products) - 1
    while low <= high:
        middle = (low + high)//2
        guess = getattr(sorted_products[middle], key)
        if guess == target: 
            return sorted_products[middle]
        elif guess > target:
            high = middle - 1
        elif guess < target:
            low = middle + 1
    return None