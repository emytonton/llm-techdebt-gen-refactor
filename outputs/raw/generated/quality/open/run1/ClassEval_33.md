<thought>*   Class: `DiscountStrategy`
    *   Purpose: Calculate total cost and final amount due after applying various discount strategies.
    *   Methods to implement:
        *   `__init__(self, customer, cart, promotion=None)`: Initialize and call `total()`.
        *   `total(self)`: Calculate the sum of (quantity * price) for all items in the cart.
        *   `due(self)`: Calculate total minus the discount provided by the `promotion` function.
        *   `FidelityPromo(order)`: 5% discount if customer fidelity > 1000.
        *   `BulkItemPromo(order)`: 10% discount on specific items if their quantity >= 20.
        *   `LargeOrderPromo(order)`: 7% discount on the whole order if there are 10 or more different products.

    *   `customer`: `{'name': '...', 'fidelity': 1200}`
    *   `cart`: `[{'product': '...', 'quantity': 14, 'price': 23.5}, ...]`
    *   `promotion`: A function (static method of the class).

    *   `total()`:
        *   Iterate through `self.cart`.
        *   Sum `item['quantity'] * item['price']`.
        *   Store this in an attribute (e.g., `self._total_cost`) or just return it. The `__init__` calls `self.total()`, but `total()` returns a float. To make `due()` efficient, I should probably store the result of `total()` in an attribute.

    *   `due()`:
        *   Get the base total.
        *   If `self.promotion` is provided, call it with `self` as the argument to get the discount amount.
        *   Subtract discount from total.
        *   Return the result.

    *   `FidelityPromo(order)`:
        *   Check `order.customer['fidelity'] > 1000`.
        *   If true, discount = `order.total() * 0.05`.
        *   Else, discount = 0.0.

    *   `BulkItemPromo(order)`:
        *   Iterate through `order.cart`.
        *   If `item['quantity'] >= 20`, discount += `item['quantity'] * item['price'] * 0.10`.
        *   Return total discount.

    *   `LargeOrderPromo(order)`:
        *   Count unique products in `order.cart`.
        *   If `len(order.cart) >= 10`, discount = `order.total() * 0.07`.
        *   Else, discount = 0.0.

    *   `__init__` calls `self.total()`. Since `total()` returns a value, I should assign it to an attribute like `self._total_cost` so `due()` doesn't have to recalculate it every time, or just call `self.total()` inside `due()`.
    *   Wait, the docstring for `total()` says it returns a float.
    *   Let's look at the `FidelityPromo` example: `DiscountStrategy.FidelityPromo(order)` returns `16.45`.
        *   Calculation: $14 \times 23.5 = 329.0$. $329.0 \times 0.05 = 16.45$. Correct.
    *   Let's look at `due()` example: `312.55`.
        *   Calculation: $329.0 - 16.45 = 312.55$. Correct.
    *   Let's look at `BulkItemPromo` example:
        *   $20 \times 23.5 = 470.0$. $470.0 \times 0.10 = 47.0$. Correct.
    *   Let's look at `LargeOrderPromo` example:
        *   Cart has 1 item. $1 < 10$. Discount = 0.0. Correct.

    *   PEP 8 compliance.
    *   Clear names.
    *   No deep nesting.
    *   Maintainable code.

    *   `total()`:
        ```python
        def total(self):
            return sum(item['quantity'] * item['price'] for item in self.cart)
        ```
    *   `due()`:
        ```python
        def due(self):
            total_cost = self.total()
            discount = 0.0
            if self.promotion:
                discount = self.promotion(self)
            return total_cost - discount
        ```
    *   `FidelityPromo(order)`:
        ```python
        @staticmethod
        def FidelityPromo(order):
            if order.customer.get('fidelity', 0) > 1000:
                return order.total() * 0.05
            return 0.0
        ```
    *   `BulkItemPromo(order)`:
        ```python
        @staticmethod
        def BulkItemPromo(order):
            discount = 0.0
            for item in order.cart:
                if item['quantity'] >= 20:
                    discount += item['quantity'] * item['price'] * 0.10
            return discount
        ```
    *   `LargeOrderPromo(order)`:
        ```python
        @staticmethod
        def LargeOrderPromo(order):
            if len(order.cart) >= 10:
                return order.total() * 0.07
            return 0.0
        ```

    *   The `__init__` method calls `self.total()`. Since `total()` returns a value and doesn't modify state, calling it in `__init__` without assigning it to anything is useless. However, the prompt says "Complete every method according to its docstring". The docstring for `__init__` doesn't explicitly say to store the total, but the code provided in the prompt *already* has `self.total()` in the `__init__`. I should probably keep it or assign it to an attribute if I want to be efficient, but to strictly follow the provided structure, I'll just leave it or assign it. Actually, looking at the provided snippet:
        ```python
        def __init__(self, customer, cart, promotion=None):
            ...
            self.customer = customer
            self.cart = cart
            self.promotion = promotion
            self.total()
        ```
        Since `total()` returns a value, calling it as a statement does nothing. I will implement `total()` to return the value as requested by its docstring.

    *   Wait, if I call `self.total()` in `__init__`, and `total()` returns a float, it's a no-op. Maybe the intention was to cache it? But the docstring for `total()` says it returns a float. I'll stick to the docstrings.

    *   `FidelityPromo`: `order.customer['fidelity'] > 1000` -> 5% of total.
    *   `BulkItemPromo`: `item['quantity'] >= 20` -> 10% of that item's total.
    *   `LargeOrderPromo`: `len(order.cart) >= 10` -> 7% of total.

    *   `customer = {'name': 'John Doe', 'fidelity': 1200}`
    *   `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    *   `total = 14 * 23.5 = 329.0`
    *   `FidelityPromo(order) = 329.0 * 0.05 = 16.45`
    *   `due = 329.0 - 16.45 = 312.55`
    *   All match.

    *   `cart = [{'product': 'product', 'quantity': 20, 'price': 23.5}]`
    *   `BulkItemPromo(order) = 20 * 23.5 * 0.10 = 47.0`
    *   Matches.

    *   `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    *   `len(cart) = 1`
    *   `1 < 10` -> `0.0`
    *   Matches.

    *   Class name: `DiscountStrategy` (Correct)
    *   Method names: `__init__`, `total`, `due`, `FidelityPromo`, `BulkItemPromo`, `LargeOrderPromo` (Correct)
    *   Signatures: Unchanged (Correct)
    *   PEP 8: Followed.
    *   Maintainable: Short methods, clear logic.

    One detail: `self.total()` in `__init__`. Since it's already there in the provided skeleton, I'll keep it, even if it's a no-op.

    Wait, looking at the `BulkItemPromo` logic: "if the quantity of a single item reaches 20 or more, each item will enjoy a 10% discount."
    This means for that specific item: `quantity * price * 0.10`.
    If there are multiple items with quantity >= 20, the discount is the sum of discounts for each such item.

    Looking at `LargeOrderPromo`: "If the quantity of different products in the order reaches 10 or more, the entire order will enjoy a 7% discount."
    This means `len(self.cart) >= 10` (assuming each dict in the list is a different product).

    Final check on `FidelityPromo`: "Customers with over 1000 points can enjoy a 5% discount on the entire order."
    `order.customer['fidelity'] > 1000`.

    Everything seems solid.

    ```python
    class DiscountStrategy:
        def __init__(self, customer, cart, promotion=None):
            self.customer = customer
            self.cart = cart
            self.promotion = promotion
            self.total()

        def total(self):
            return sum(item['quantity'] * item['price'] for item in self.cart)

        def due(self):
            total_cost = self.total()
            discount = self.promotion(self) if self.promotion else 0.0
            return total_cost - discount

        @staticmethod
        def FidelityPromo(order):
            if order.customer.get('fidelity', 0) > 1000:
                return order.total() * 0.05
            return 0.0

        @staticmethod
        def BulkItemPromo(order):
            discount = 0.0
            for item in order.cart:
                if item['quantity'] >= 20:
                    discount += item['quantity'] * item['price'] * 0.10
            return discount

        @staticmethod
        def LargeOrderPromo(order):
            if len(order.cart) >= 10:
                return order.total() * 0.07
            return 0.0
    ```

    Wait, one small detail: `self.total()` in `__init__`. If I want to be strictly clean, I'd remove it, but the prompt says "Complete every method... keep the class name, method names and signatures unchanged." It doesn't explicitly forbid removing a line inside a method, but usually, it's safer to keep the structure provided. However, `self.total()` is a method call that returns a value. In Python, calling a function and not using its return value is valid.

    Actually, looking at the `__init__` provided:
    ```python
    def __init__(self, customer, cart, promotion=None):
        ...
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()
    ```
    I will keep it exactly as is.

    One more check on `BulkItemPromo`: "if the quantity of a single item reaches 20 or more, each item will enjoy a 10% discount."
    Example: `cart = [{'product': 'product', 'quantity': 20, 'price': 23.5}]`
    `20 * 23.5 * 0.10 = 47.0`.
    My code: `discount += item['quantity'] * item['price'] * 0.10`.
    This is correct.

    One more check on `LargeOrderPromo`: "If the quantity of different products in the order reaches 10 or more, the entire order will enjoy a 7% discount."
    Example: `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    `len(cart) = 1`. `1 < 10`. Discount = 0.0.
    My code: `if len(order.cart) >= 10: return order.total() * 0.07`.
    This is correct.

    Final check on `FidelityPromo`: "Customers with over 1000 points can enjoy a 5% discount on the entire order."
    Example: `customer = {'name': 'John Doe', 'fidelity': 1200}`
    `1200 > 1000`. Discount = `329.0 * 0.05 = 16.45`.
    My code: `if order.customer.get('fidelity', 0) > 1000: return order.total() * 0.05`.
    This is correct.</thought>```python
class DiscountStrategy:
    """
    This is a class that allows to use different discount strategy based on shopping credit or shopping cart in supermarket.
    """

    def __init__(self, customer, cart, promotion=None):
        """
        Initialize the DiscountStrategy with customer information, a cart of items, and an optional promotion.
        :param customer: dict, customer information
        :param cart: list of dicts, a cart of items with details
        :param promotion: function, optional promotion applied to the order
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]
        >>> DiscountStrategy(customer, cart, DiscountStrategy.FidelityPromo)
        """
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()

    def total(self):
        """
        Calculate the total cost of items in the cart.
        :return: float, total cost of items
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]
        >>> ds = DiscountStrategy(customer, cart)
        >>> ds.total()
        329.0
        """
        return sum(item['quantity'] * item['price'] for item in self.cart)

    def due(self):
        """
        Calculate the final amount to be paid after applying the discount.
        :return: float, final amount to be paid
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]
        >>> ds = DiscountStrategy(customer, cart, DiscountStrategy.FidelityPromo)
        >>> ds.due()
        312.55
        """
        total_cost = self.total()
        discount = self.promotion(self) if self.promotion else 0.0
        return total_cost - discount

    @staticmethod
    def FidelityPromo(order):
        """
        Calculate the discount based on the fidelity points of the customer.
        Customers with over 1000 points can enjoy a 5% discount on the entire order.
        :param order: object, the order to apply the discount to
        :return: float, discount amount
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]
        >>> order = DiscountStrategy(customer, cart, DiscountStrategy.FidelityPromo)
        >>> DiscountStrategy.FidelityPromo(order)
        16.45
        """
        if order.customer.get('fidelity', 0) > 1000:
            return order.total() * 0.05
        return 0.0

    @staticmethod
    def BulkItemPromo(order):
        """
        Calculate the discount based on bulk item quantity in the order.
        In the same order, if the quantity of a single item reaches 20 or more, 
        each item will enjoy a 10% discount.
        :param order: object, the order to apply the discount to
        :return: float, discount amount
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 20, 'price': 23.5}]
        >>> order = DiscountStrategy(customer, cart, DiscountStrategy.BulkItemPromo)
        >>> DiscountStrategy.BulkItemPromo(order)
        47.0
        """
        discount = 0.0
        for item in order.cart:
            if item['quantity'] >= 20:
                discount += item['quantity'] * item['price'] * 0.10
        return discount

    @staticmethod
    def LargeOrderPromo(order):
        """
        Calculate the discount based on the number of different products in the order.
        If the quantity of different products in the order reaches 10 or more, 
        the entire order will enjoy a 7% discount.
        :param order: object, the order to apply the discount to
        :return: float, discount amount
        >>> customer = {'name': 'John Doe', 'fidelity': 1200}
        >>> cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]
        >>> order = DiscountStrategy(customer, cart, DiscountStrategy.LargeOrderPromo)
        >>> DiscountStrategy.LargeOrderPromo(order)
        0.0
        """
        if len(order.cart) >= 10:
            return order.total() * 0.07
        return 0.0
```