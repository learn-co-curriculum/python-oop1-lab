class Book:
    def __init__(self, title, page_count):
        # Initialize the book's title and page count
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        # Return the book's page count
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Check that the page count is an integer
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        # Display a message when turning a page
        print("Flipping the page...wow, you read fast!")