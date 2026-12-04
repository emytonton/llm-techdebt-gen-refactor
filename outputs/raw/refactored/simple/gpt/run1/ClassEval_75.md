```python
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class CartItem:
    """Represents an item in the shopping cart with price and quantity."""
    price: float
    quantity: int


class ShoppingCart:
    """
    Manages items, their prices, quantities, and allows adding, removing,
    viewing items, and calculating the total price.
    """

    def __init__(self) -> None:
        """Initialize the shopping cart as an empty dictionary."""
        self._items: Dict[str, CartItem] = {}

    def add_item(self, item: str, price: float, quantity: int = 1) -> None:
        """
        Add an item to the shopping cart.

        :param item: Name of the item to add
        :param price: Price of the item
        :param quantity: Number of items to add (default: 1)
        :return: None
        :raises ValueError: If quantity is not positive or price is negative

        >>> cart = ShoppingCart()
        >>> cart.add_item("apple", 1.0, 5)
        >>> cart.view_items()
        {'apple': {'price': 1.0, 'quantity': 5}}
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if price < 0:
            raise ValueError("Price cannot be negative")

        if item in self._items:
            self._items[item].quantity += quantity
        else:
            self._items[item] = CartItem(price=price, quantity=quantity)

    def remove_item(self, item: str, quantity: int = 1) -> None:
        """
        Remove a specified quantity of an item from the shopping cart.

        :param item: Name of the item to remove
        :param quantity: Quantity to remove (default: 1)
        :return: None
        :raises KeyError: If item is not in the cart
        :raises ValueError: If quantity is not positive

        >>> cart = ShoppingCart()
        >>> cart.add_item("apple", 1.0, 5)
        >>> cart.remove_item("apple", 3)
        >>> cart.view_items()
        {'apple': {'price': 1.0, 'quantity': 2}}
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if item not in self._items:
            raise KeyError(f"Item '{item}' not found in cart")

        self._items[item].quantity -= quantity
        if self._items[item].quantity <= 0:
            del self._items[item]

    def view_items(self) -> Dict[str, Dict[str, Any]]:
        """
        Return a copy of the current shopping cart items.

        :return: Dictionary of items with their price and quantity

        >>> cart = ShoppingCart()
        >>> cart.add_item("apple", 1.0, 5)
        >>> cart.remove_item("apple", 3)
        >>> cart.view_items()
        {'apple': {'price': 1.0, 'quantity': 2}}
        """
        return {
            name: {"price": item.price, "quantity": item.quantity}
            for name, item in self._items.items()
        }

    def total_price(self) -> float:
        """
        Calculate the total price of all items in the shopping cart.

        :return: Total price as a float

        >>> cart = ShoppingCart()
        >>> cart.add_item("apple", 1.0, 5)
        >>> cart.add_item("banana", 2.0, 3)
        >>> cart.total_price()
        11.0
        """
        return sum(item.price * item.quantity for item in self._items.values())
```