```python
from dataclasses import dataclass
from typing import Dict, Optional, Union


@dataclass
class _Item:
    """Internal representation of a vending machine item."""
    price: float
    quantity: int


class VendingMachine:
    """
    Simulates a vending machine with inventory management, coin handling, and purchasing.
    """

    def __init__(self) -> None:
        """Initializes an empty inventory and zero balance."""
        self._inventory: Dict[str, _Item] = {}
        self._balance: float = 0.0

    def add_item(self, item_name: str, price: float, quantity: int) -> None:
        """
        Adds a product to the vending machine's inventory.

        :param item_name: Name of the product.
        :param price: Price of the product.
        :param quantity: Initial quantity of the product.
        """
        self._inventory[item_name] = _Item(price=price, quantity=quantity)

    def insert_coin(self, amount: float) -> float:
        """
        Inserts coins into the vending machine.

        :param amount: Amount of coins inserted.
        :return: Updated balance.
        """
        self._balance += amount
        return self._balance

    def purchase_item(self, item_name: str) -> Union[float, bool]:
        """
        Attempts to purchase an item.

        :param item_name: Name of the item to purchase.
        :return: Remaining balance if successful, False otherwise.
        """
        item = self._inventory.get(item_name)
        if not self._is_purchase_valid(item):
            return False

        item.quantity -= 1
        self._balance -= item.price
        return self._balance

    def restock_item(self, item_name: str, quantity: int) -> bool:
        """
        Restocks an existing item.

        :param item_name: Name of the item to restock.
        :param quantity: Quantity to add.
        :return: True if item exists and was restocked, False otherwise.
        """
        if item_name not in self._inventory:
            return False

        self._inventory[item_name].quantity += quantity
        return True

    def display_items(self) -> Union[str, bool]:
        """
        Returns a formatted string of all items.

        :return: Formatted item list or False if inventory is empty.
        """
        if not self._inventory:
            return False

        lines = [
            f"{name} - ${item.price:.2f} [{item.quantity}]"
            for name, item in self._inventory.items()
        ]
        return "\n".join(lines)

    def _is_purchase_valid(self, item: Optional[_Item]) -> bool:
        """Checks if an item exists, is in stock, and balance is sufficient."""
        return (
            item is not None
            and item.quantity > 0
            and self._balance >= item.price
        )
```