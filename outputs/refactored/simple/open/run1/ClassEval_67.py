class Order:
    """
    The class manages restaurant orders by allowing the addition of dishes, 
    calculation of the total cost, and checkout.
    """

    def __init__(self):
        """
        Initialize the order management system.
        self.menu: stores the dishes of restaurant inventory.
        self.selected_dishes: stores the dishes selected by the customer.
        self.sales: stores the sales multipliers for each dish.
        """
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def add_dish(self, dish):
        """
        Check the self.menu and add into self.selected_dish if the dish count is valid.
        And if the dish has successfully been added, change the count in self.menu.
        
        :param dish: dict, the information of dish. dish = {"dish": dish name, "count": count, "price": price}
        :return: True if successfully added, or False otherwise.
        """
        dish_name = dish.get("dish")
        requested_count = dish.get("count", 0)

        for item in self.menu:
            if item["dish"] == dish_name and item["count"] >= requested_count:
                item["count"] -= requested_count
                self.selected_dishes.append(dish)
                return True
        return False

    def calculate_total(self):
        """
        Calculate the total price of dishes that have been ordered. 
        Multiply the count, price, and sales multiplier.
        
        :return: float, the final total price.
        """
        total = sum(
            item["count"] * item["price"] * self.sales.get(item["dish"], 1.0)
            for item in self.selected_dishes
        )
        return float(total)

    def checkout(self):
        """
        Check out the dishes ordered. If the self.selected_dishes is not empty, 
        invoke the calculate_total method to check out.
        
        :return: False if the self.selected_dishes is empty, or total (float) otherwise.
        """
        if not self.selected_dishes:
            return False
        return self.calculate_total()
