```python
from typing import List, Dict, Any, Union, Optional


class Order:
    """
    The class manages restaurant orders by allowing the addition of dishes,
    calculation of the total cost, and checkout.
    """

    def __init__(self):
        """
        Initialize the order management system.
        self.menu stores the dishes of restaurant inventory.
        menu = [{"dish": dish name, "price": price, "count": count}, ...]
        self.selected_dishes stores the dishes selected by customer.
        selected_dish = {"dish": dish name, "count": count, "price": price}
        self.sales stores the sales of each dish.
        sales = {dish name: sales factor}
        """
        self.menu: List[Dict[str, Any]] = []
        self.selected_dishes: List[Dict[str, Any]] = []
        self.sales: Dict[str, float] = {}

    def add_dish(self, dish: Dict[str, Any]) -> bool:
        """
        Check the self.menu and add into self.selected_dishes if the dish count is valid.
        And if the dish has successfully been added, change the count in self.menu.
        :param dish: dict, the information of dish. dish = {"dish": dish name, "count": count, "price": price}
        :return: True if successfully added, or False otherwise.
        >>> order = Order()
        >>> order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        >>> order.add_dish({"dish": "dish1", "price": 10, "count": 3})
        True
        """
        dish_name = dish.get("dish")
        requested_count = dish.get("count")
        dish_price = dish.get("price")

        # Validate input parameters
        if dish_name is None or requested_count is None or dish_price is None:
            return False
        if not isinstance(requested_count, int) or requested_count <= 0:
            return False

        # Find the dish in menu
        menu_item = self._find_menu_item(dish_name)
        if menu_item is None:
            return False

        # Check availability
        if menu_item["count"] < requested_count:
            return False

        # Reduce menu count
        menu_item["count"] -= requested_count

        # Add to selected_dishes
        self.selected_dishes.append({
            "dish": dish_name,
            "count": requested_count,
            "price": dish_price
        })
        return True

    def _find_menu_item(self, dish_name: str) -> Optional[Dict[str, Any]]:
        """Find a menu item by dish name."""
        for item in self.menu:
            if item.get("dish") == dish_name:
                return item
        return None

    def calculate_total(self) -> float:
        """
        Calculate the total price of dishes that have been ordered.
        Multiply the count, price and sales factor.
        :return total: float, the final total price.
        >>> order = Order()
        >>> order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        >>> order.sales = {"dish1": 0.8}
        >>> order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        True
        >>> order.calculate_total()
        32.0
        """
        total = 0.0
        for selected in self.selected_dishes:
            dish_name = selected["dish"]
            count = selected["count"]
            price = selected["price"]
            sales_factor = self.sales.get(dish_name, 1.0)
            total += count * price * sales_factor
        return total

    def checkout(self) -> Union[float, bool]:
        """
        Check out the dishes ordered. If the self.selected_dishes is not empty,
        invoke the calculate_total method to check out.
        :return False if the self.selected_dishes is empty, or total
        (return value of calculate_total) otherwise.
        >>> order = Order()
        >>> order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        >>> order.sales = {"dish1": 0.8}
        >>> order.add_dish({"dish": "dish1", "price": 10, "count": 4})
        True
        >>> order.checkout()
        32.0
        """
        if not self.selected_dishes:
            return False
        return self.calculate_total()
```