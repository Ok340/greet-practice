from greet import greet


def test_greet_basic():
    assert greet("world") == "Hello, world!"


def test_greet_empty():
    assert greet("") == "Hello, !"


def test_greet_with_spaces():
    assert greet("Jane Doe") == "Hello, Jane Doe!"
