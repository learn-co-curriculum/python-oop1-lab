#!/usr/bin/env python3

class Coffee:
    pass
    def __init__(self, size, price):
        self.size = size
        self.price = price

    def size(self):
        return self.size

    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self.size = value
        else:
            print("size must be Small, Medium, or Large.")

    def tip(self):
        print("This coffee is great, here's a tip!")
        self.price += 1

coffee_size = input("Enter coffee size: ")
coffee_price = float(input("Enter coffee price: "))

coffee1 = Coffee(coffee_size, coffee_price)
coffee1.tip()
print("New coffee price:", coffee1.price)
    


