
# Bookstore OOP Lab

## Description
This project demonstrates Object-Oriented Programming (OOP) in Python by creating two classes: Book and Coffee.

## Features

### Book Class
- Stores a book's title and page count.
- Validates that the page count is an integer.
- Includes a turn_page() method that displays a page-turning message.

### Coffee Class
- Stores the coffee size and price.
- Validates that the size is Small, Medium, or Large.
- Includes a tip() method that displays a message and increases the price by 1.

## Technologies
- Python
- Pytest
- Pipenv

## Installation

Clone the repository:

    git clone https://github.com/terecintamocheche-arch/python-oop1-lab.git

Navigate into the project:

    cd python-oop1-lab

Install dependencies:

    pipenv install

Activate the environment:

    pipenv shell

## Running Tests

Run all tests using:

    pytest

Run Book tests:

    pytest testing/book_test.py

Run Coffee tests:

    pytest testing/coffee_test.py

## Project Structure

    lib/
        book.py
        coffee.py
    testing/
        book_test.py
        coffee_test.py

## Screenshots

The screenshot below shows the completed project and passing tests.

![Completed Bookstore OOP Lab](screenshots/completed-work.png)
