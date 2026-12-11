class Coffee:
    def __init__(self, size, price):
        # Initialize the coffee size and price
        self.size = size
        self.price = price

    @property
    def size(self):
        # Return the coffee size
        return self._size

    @size.setter
    def size(self, value):
        # Check that the coffee size is valid
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        # Display a message and increase the coffee price by 1
        print("This coffee is great, here’s a tip!")
        self.price += 1