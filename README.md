
# Bookstore – Object-Oriented Programming in Python

A Python project demonstrating Object-Oriented Programming (OOP) through two classes: `Book` and `Coffee`.

The project models a bookstore's books and coffee products using classes, constructors, properties, validation, and instance methods.

## Features

### Book class

Located in `lib/book.py`.

- Initializes a book with a title and page count.
- Uses a property to manage the page count.
- Ensures the page count is an integer.
- Displays an error message when an invalid page count is assigned.
- Provides a `turn_page()` method that displays a page-turning message.

### Coffee class

Located in `lib/coffee.py`.

- Initializes coffee with a size and price.
- Uses a property to manage and validate coffee size.
- Accepts `Small`, `Medium`, or `Large`.
- Displays an error message for an invalid size.
- Provides a `tip()` method that displays a message and increases the coffee price by 1.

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
├── Pipfile
├── Pipfile.lock
├── pytest.ini
└── README.md
```

## Requirements

- Python 3.8.13
- Pipenv
- pytest

## Installation and Setup

Clone the repository:

```bash
git clone git@github.com:Leonard371832/python-oop1-lab.git
cd python-oop1-lab
```

Install the project dependencies:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

## Running the Tests

Run the complete test suite:

```bash
pytest -q
```

Run the Book tests separately:

```bash
pytest -q lib/testing/book_test.py
```

Run the Coffee tests separately:

```bash
pytest -q lib/testing/coffee_test.py
```

The tests verify class initialization, property validation, and the expected behavior of both classes.

## Screenshot of Completed Work

The screenshot below shows the completed implementation and successful test results.

![Completed Bookstore OOP Lab](screenshots/bookstore-completed.png)  

## Concepts Demonstrated

- Python classes and objects
- Constructors (`__init__`)
- Instance attributes
- Properties and setters
- Data validation
- Instance methods
- Encapsulation
- Automated testing with pytest

## Repository

[GitHub Repository](https://github.com/Leonard371832/python-oop1-lab)
