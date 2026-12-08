class Book:
    """Models a book that can be read online."""

    def __init__(self, title, page_count):
        # Title and page_count are required arguments.
        self.title = title
        # Goes through the page_count property setter, which validates it.
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the number of pages in the book."""
        return getattr(self, "_page_count", None)

    @page_count.setter
    def page_count(self, value):
        # Only accept whole numbers; otherwise print an error message.
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning to the next page."""
        print("Flipping the page...wow, you read fast!")