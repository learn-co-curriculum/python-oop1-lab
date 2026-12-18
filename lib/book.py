
#!/usr/bin/env python3

class Book:
    # Initialize a book with its title and page count.
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    # Getter: retrieve the book's page count.
    @property
    def page_count(self):
        return self._page_count

    # Setter: make sure the page count is an integer.
    @page_count.setter
    def page_count(self, value):
        if type(value) is int:
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Display a message when the reader turns a page.
    def turn_page(self):
        print("Flipping the page...wow, you read fast!")

        