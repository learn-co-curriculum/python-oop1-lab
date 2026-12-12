#!/usr/bin/env python3

class Coffee:
    SIZES = ("small", "medium", "large")

    def __init__(self, size, price):
        if size not in self.SIZES:
            raise ValueError("Size must be either small, medium or large!")
        self.size = size

        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError(f"Price must be a non-negative number, got {price!r}")
        self.price = float(price)

    def tip(self):
        print("This coffee is great, here's a tip!")
        self.price += 1


c = Coffee("medium", 3.50)
print(c.size)          # medium
print(c.price)         # 3.5
c.tip()
print(c.price)         # 4.5
Coffee("huge", 3.50)   # ValueError: Size must be one of (...), got 'huge'