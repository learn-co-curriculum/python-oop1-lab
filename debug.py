

from lib.book import Book
from lib.coffee import Coffee


# Create Book objects
book1 = Book("Python Basics", 250)
book2 = Book("Learning OOP", 180)

print("BOOKS")
print(book1.title)
print(book1.page_count)
book1.turn_page()

print(book2.title)
print(book2.page_count)


# Create Coffee objects
coffee1 = Coffee("Small", 5)
coffee2 = Coffee("Large", 8)

print("\nCOFFEE")
print(coffee1.size)
print(coffee1.price)

coffee1.tip()
print("New price:", coffee1.price)

print(coffee2.size)
print(coffee2.price)