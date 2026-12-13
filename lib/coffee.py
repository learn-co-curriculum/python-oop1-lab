#!/usr/bin/env python3

class Coffee:
    """A class representing a coffee in the bookstore."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        """
        Initialize a Coffee instance.

        Args:
            size (str): The size of the coffee (Small, Medium, or Large).
            price (float): The price of the coffee.
        """
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Validate that size is Small, Medium, or Large before setting it."""
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Add a tip to the coffee price and print a thank-you message."""
        print("This coffee is great, here's a tip!")
        self.price += 1