from lib.coffee import Coffee


def test_coffee_initialization_and_tip(capsys):
    coffee = Coffee("Medium", 5)
    assert coffee.size == "Medium"
    assert coffee.price == 5

    coffee.tip()
    captured = capsys.readouterr()
    assert "This coffee is great, here’s a tip!" in captured.out
    assert coffee.price == 6


def test_coffee_size_validation(capsys):
    coffee = Coffee("Small", 4)
    coffee.size = "ExtraLarge"
    captured = capsys.readouterr()
    assert "size must be Small, Medium, or Large" in captured.out
    assert coffee.size == "Small"