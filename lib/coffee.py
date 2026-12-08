
class Coffee:
    """Models a coffee sold at the bookstore."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # Size and price are required arguments.
        self.size = size  # Goes through the size property setter
        self.price = price

    @property
    def size(self):
        """Return the size of the coffee."""
        return getattr(self, "_size", None)

    @size.setter
    def size(self, value):
        # Only Small, Medium, or Large are allowed.
        if value in Coffee.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Leave a tip, which increases the price by 1."""
        print("This coffee is great, here's a tip!")
        self.price += 1