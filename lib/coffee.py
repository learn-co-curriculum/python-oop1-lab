#!/usr/bin/env python3

class Coffee:
    """A coffee with a size and a price."""

    def __init__(self, size, price):
        self.size = size  # runs the setter below
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # Only these three sizes are allowed
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1