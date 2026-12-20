#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        if size in ["Small", "Medium", "Large"]:
            self._size = size
        else:
            print("size must be Small, Medium, or Large")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        self._price = price

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1