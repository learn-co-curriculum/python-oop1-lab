   
class Book:
    """Represents a book in the bookstore."""

    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the book's page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Ensure the page count is an integer."""
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Display a message when the reader turns a page."""
        print("Flipping the page...wow, you read fast!")
