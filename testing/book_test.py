from lib.book import Book


def test_book_initialization_and_turn_page(capsys):
    book = Book("Clean Code", 464)
    assert book.title == "Clean Code"
    assert book.page_count == 464

    book.turn_page()
    captured = capsys.readouterr()
    assert "Flipping the page...wow, you read fast!" in captured.out


def test_book_page_count_validation(capsys):
    book = Book("Pragmatic Programmer", 352)
    book.page_count = "not an integer"
    captured = capsys.readouterr()
    assert "page_count must be an integer" in captured.out
    assert book.page_count == 352