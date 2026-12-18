# Bookstore – Object-Oriented Programming Lab

A beginner-friendly Python project demonstrating Object-Oriented Programming (OOP) through two classes: `Book` and `Coffee`.

## Project Overview

This project models two objects found in a bookstore: an online book and a coffee.

It demonstrates:
- Python classes and objects.
- Constructors using `__init__`.
- Instance attributes.
- Properties and setters.
- Input validation.
- Instance methods.

## Features

### Book

The `Book` class:
- Accepts a title and page count when created.
- Validates that the page count is an integer.
- Displays a message when a reader turns a page.

Example:

```python
book = Book("And Then There Were None", 272)

print(book.title)
print(book.page_count)

book.turn_page()
```

Expected output:

```text
And Then There Were None
272
Flipping the page...wow, you read fast!
```

### Coffee

The `Coffee` class:
- Accepts a size and price when created.
- Allows only Small, Medium, or Large sizes.
- Provides a `tip()` method that displays a message and increases the price by 1.

Example:

```python
coffee = Coffee("Large", 3.50)

coffee.tip()

print(coffee.price)
```

Expected output:

```text
This coffee is great, here’s a tip!
4.5
```

## Project Structure

```text
python-oop1-lab/
├── lib/
│   ├── book.py
│   ├── coffee.py
│   └── testing/
│       ├── book_test.py
│       ├── coffee_test.py
│       └── conftest.py
├── README.md
├── Pipfile
└── Pipfile.lock
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Ivy94Kemmy/python-oop1-lab.git
cd python-oop1-lab
```

Install dependencies using Pipenv:

```bash
pipenv install
```

Run commands inside the virtual environment using:

```bash
pipenv run python
```

## Running Tests

Run all tests:

```bash
pipenv run python -m pytest -v lib/testing
```

Run Book tests:

```bash
pipenv run python -m pytest -v lib/testing/book_test.py
```

Run Coffee tests:

```bash
pipenv run python -m pytest -v lib/testing/coffee_test.py
```

## Test Results

All seven automated tests passed successfully.

![Book and Coffee test results](screenshots/book-coffee-tests.png)

## Technologies Used

- Python 3.8.13
- Pytest
- Pipenv
- Git and GitHub

## Author

Ivy Kemunto

This project was completed as part of the Moringa School Python Object-Oriented Programming coursework.
