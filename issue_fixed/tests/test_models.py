import pytest
from app.models import Item

def test_valid_item():
    item = Item(name="apple", quantity=10, price=2.5)
    assert item.quantity == 10

def test_invalid_quantity():
    with pytest.raises(ValueError):
        Item(name="apple", quantity=-1, price=2.5)
