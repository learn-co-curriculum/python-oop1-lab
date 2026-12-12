class Book:
    def __init__(self, title, page_count):
        self.title = title
        if not isinstance(page_count, int) or page_count < 0:
            raise ValueError(f"{page_count!r} must be a non-negative integer!")
        self.page_count = page_count
        self.current_page = 1

    def turn_page(self):
        if self.current_page < self.page_count:
            self.current_page += 1
            print("Flipping the page... Wow, you read so fast!")
        else:
            print("You're already at the last page.")


b = Book("Dune", 412)
b.turn_page()
print(b.current_page)   # 2
Book("Bad", "lots")     # ValueError: 'lots' must be a non-negative integer!