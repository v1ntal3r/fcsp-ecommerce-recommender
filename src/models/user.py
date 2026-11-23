"""User roles and login.

Owner: Nare. User is the base class, Customer and Manager inherit from it.
"""

from __future__ import annotations


class User:
    """Base class for everyone who can log in."""

    def __init__(self, username: str, password: str) -> None:
        raise NotImplementedError("User.__init__ (Nare)")


class Customer(User):
    """Customer with a budget, preferred categories and saved favourites."""


class Manager(User):
    """Manager who may add, edit and delete products."""


def login(username: str, password: str) -> User | None:
    """Check the credentials against data/users.csv.

    Returns a Customer or Manager, or None (with a clear message) if the
    login is wrong.
    """
    raise NotImplementedError("login (Nare)")
