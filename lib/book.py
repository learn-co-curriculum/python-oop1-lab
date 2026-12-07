#!/usr/bin/env python3

class Book:
    pass
     def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count
    
    def page_count(self):
        return self.page_count
    
    def page_count(self, value):
        if isinstance(value, int):
            self.page_count = value
        else:
            print("page_count must be an integer.")
    
    def turn_page(self):
            print("Flipping the page...wow, you read fast!")

title = input("Enter book title: ")
pages = input("Enter number of pages: ")

book1 = Book(title, int(pages))
book1.turn_page()
    
    
    
        