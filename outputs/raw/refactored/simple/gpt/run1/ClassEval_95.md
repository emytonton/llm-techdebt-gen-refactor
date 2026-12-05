```python
from typing import Dict, Any, Union


class Warehouse:
    """
    Manages inventory and orders for a warehouse system.

    Handles product inventory tracking, order creation, and order status management.
    """

    # Constants for order statuses
    DEFAULT_ORDER_STATUS = "Shipped"

    # Dictionary keys for consistent access
    PRODUCT_NAME_KEY = "name"
    PRODUCT_QUANTITY_KEY = "quantity"
    ORDER_PRODUCT_ID_KEY = "product_id"
    ORDER_QUANTITY_KEY = "quantity"
    ORDER_STATUS_KEY = "status"

    def __init__(self) -> None:
        """Initialize empty inventory and orders dictionaries."""
        self.inventory: Dict[int, Dict[str, Any]] = {}
        self.orders: Dict[int, Dict[str, Any]] = {}

    def add_product(self, product_id: int, name: str, quantity: int) -> None:
        """
        Add a product to inventory or update quantity if it already exists.

        Args:
            product_id: Unique identifier for the product
            name: Product name
            quantity: Quantity to add

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.inventory
        {1: {'name': 'product1', 'quantity': 3}}
        """
        if product_id in self.inventory:
            self.inventory[product_id][self.PRODUCT_QUANTITY_KEY] += quantity
        else:
            self.inventory[product_id] = {
                self.PRODUCT_NAME_KEY: name,
                self.PRODUCT_QUANTITY_KEY: quantity
            }

    def update_product_quantity(self, product_id: int, quantity: int) -> Union[bool, None]:
        """
        Update the quantity of an existing product in inventory.

        Args:
            product_id: Unique identifier for the product
            quantity: Quantity to add (can be negative to reduce)

        Returns:
            False if product doesn't exist, None otherwise

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.update_product_quantity(1, -1)
        >>> warehouse.inventory
        {1: {'name': 'product1', 'quantity': 2}}
        """
        if product_id not in self.inventory:
            return False

        self.inventory[product_id][self.PRODUCT_QUANTITY_KEY] += quantity

    def get_product_quantity(self, product_id: int) -> Union[int, bool]:
        """
        Get the quantity of a specific product.

        Args:
            product_id: Unique identifier for the product

        Returns:
            Product quantity if found, False otherwise

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.get_product_quantity(1)
        3
        >>> warehouse.get_product_quantity(2)
        False
        """
        product = self.inventory.get(product_id)
        if product is None:
            return False
        return product[self.PRODUCT_QUANTITY_KEY]

    def create_order(self, order_id: int, product_id: int, quantity: int) -> Union[bool, None]:
        """
        Create a new order for a product.

        Args:
            order_id: Unique identifier for the order
            product_id: Product to order
            quantity: Quantity to order

        Returns:
            False if product doesn't exist or insufficient quantity, None otherwise

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.create_order(1, 1, 2)
        >>> warehouse.orders
        {1: {'product_id': 1, 'quantity': 2, 'status': 'Shipped'}}
        >>> warehouse.create_order(1, 2, 2)
        False
        """
        product = self.inventory.get(product_id)
        if product is None:
            return False

        if product[self.PRODUCT_QUANTITY_KEY] < quantity:
            return False

        self.orders[order_id] = {
            self.ORDER_PRODUCT_ID_KEY: product_id,
            self.ORDER_QUANTITY_KEY: quantity,
            self.ORDER_STATUS_KEY: self.DEFAULT_ORDER_STATUS
        }

    def change_order_status(self, order_id: int, status: str) -> Union[bool, None]:
        """
        Change the status of an existing order.

        Args:
            order_id: Unique identifier for the order
            status: New status for the order

        Returns:
            False if order doesn't exist, None otherwise

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.create_order(1, 1, 2)
        >>> warehouse.change_order_status(1, "done")
        >>> warehouse.orders
        {1: {'product_id': 1, 'quantity': 2, 'status': 'done'}}
        """
        if order_id not in self.orders:
            return False

        self.orders[order_id][self.ORDER_STATUS_KEY] = status

    def track_order(self, order_id: int) -> Union[str, bool]:
        """
        Get the status of a specific order.

        Args:
            order_id: Unique identifier for the order

        Returns:
            Order status if found, False otherwise

        >>> warehouse = Warehouse()
        >>> warehouse.add_product(1, "product1", 3)
        >>> warehouse.create_order(1, 1, 2)
        >>> warehouse.track_order(1)
        'Shipped'
        """
        order = self.orders.get(order_id)
        if order is None:
            return False
        return order[self.ORDER_STATUS_KEY]
```