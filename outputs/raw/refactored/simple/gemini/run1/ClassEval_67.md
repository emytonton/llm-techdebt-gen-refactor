```python
class Order:
    """
    The class manages restaurant orders by allowing the addition of dishes, calculation of the total cost, and checkout.
    """

    def __init__(self):
        """
        Initialize the order management system
        self.menu stores the dishes of restaurant inventory
        menu = [{"dish": dish name, "price": price, "count": count}, ...]
        self.selected_dishes stores the dishes selected by customer
        selected_dish = {"dish": dish name, "count": count, "price": price}
        self.sales stores the sales of each dish
        sales = {dish name: sales}
        """
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def _find_menu_item(self, dish_name):
        """Helper method to find a menu item by dish name."""
        for item in self.menu:
            if item.get("dish") == dish_name:
                return item
        return None

    def _find_selected_item(self, dish_name):
        """Helper method to find a selected dish by dish name."""
        for item in self.selected_dishes:
            if item.get("dish") == dish_name:
                return item
        return None

    def add_dish(self, dish):
        """
        Check the self.menu and add into self.selected_dish if the dish count is valid.
        And if the dish has successfully been added, change the count in self.menu.
        :param dish: dict, the information of dish. dish = {"dish": dish name, "count": count, "price": price}
        :return: True if successfully added, or False otherwise.
        >>> order = Order()
        >>> order.menu.append({"dish": "dish1", "price": 10, "count": 5})
        >>> order.add_dish({"dish": "dish1", "price": 10, "count": 3})
        True
        """
        dish_name = dish.get("dish")
        requested_count = dish.get("count", 0)

        if requested_count <= 0:
            return False

        menu_item = self._find_menu_item(dish_name)
        if not menu_item or menu_item.get("count", 0) < requested_count:
            return False

        # Update inventory
        menu_item["count"] -= requested_count

        # Update selected dishes
        selected_item = self._find_selected_item(dish_name)
        if selected_item:
            selected_item["count"] += requested_count
        else:
            self.selected_dishes.append({
                "dish": dish_name,
                "count": requested_count,
                "price": dish.get("price", menu_item.get("price"))
            })

        return True

    def calculate_total(self):
        """
        Calculate the total price of dishes that have been ordered. Multiply the count, price and sales.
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
        for item in self.selected_dishes:
            dish_name = item.get("dish")
            count = item.get("count", 0)
            price = item.get("price", 0.0)
            discount = self.sales.get(dish_name, 1.0)
            
            total += count * price * discount

        return float(total)

    def checkout(self):
        """
        Check out the dishes ordered. If the self.selected_dishes is not empty, invoke the calculate_total
        method to check out.
        :return False if the self.selected_dishes is empty, or total (return value of calculate_total) otherwise.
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