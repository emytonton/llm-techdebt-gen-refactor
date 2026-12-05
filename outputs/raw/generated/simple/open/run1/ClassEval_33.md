<thought>*   Class Name: `DiscountStrategy`
    *   Purpose: Calculate total cost and final amount due based on various discount strategies.
    *   Methods to implement:
        *   `__init__(self, customer, cart, promotion=None)`
        *   `total(self)`
        *   `due(self)`
        *   `FidelityPromo(order)` (static method)
        *   `BulkItemPromo(order)` (static method)
        *   `LargeOrderPromo(order)` (static method)

    *   `customer`: dict (e.g., `{'name': 'John Doe', 'fidelity': 1200}`)
    *   `cart`: list of dicts (e.g., `[{'product': 'product', 'quantity': 14, 'price': 23.5}]`)
    *   `promotion`: function (optional)

    *   `__init__`:
        *   Assign `customer`, `cart`, `promotion`.
        *   Call `self.total()`. Wait, the docstring says `self.total()`, but `total()` returns a value. Usually, `__init__` doesn't return anything. Let's see if `total()` should store the result in an attribute. Looking at the `total()` docstring, it returns a float. If `__init__` calls `self.total()`, it's just calculating it and discarding the result unless I store it. However, the prompt says "Complete every method according to its docstring". The `__init__` docstring shows `self.total()` being called. I'll store it as `self._total` or just call it. Actually, looking at the `due()` method, it will likely need the total.

    *   `total(self)`:
        *   Calculate sum of `quantity * price` for all items in `cart`.
        *   Return the float.

    *   `due(self)`:
        *   Calculate total cost using `self.total()`.
        *   If `self.promotion` is provided, calculate the discount using `self.promotion(self)`.
        *   Subtract discount from total.
        *   Return the final amount.

    *   `FidelityPromo(order)`:
        *   Check `order.customer['fidelity']`.
        *   If `fidelity > 1000`, discount = `order.total() * 0.05`.
        *   Else, discount = 0.0.
        *   Return discount.
        *   *Check example*: `14 * 23.5 = 329.0`. `329.0 * 0.05 = 16.45`. Correct.

    *   `BulkItemPromo(order)`:
        *   Iterate through `order.cart`.
        *   If `item['quantity'] >= 20`, discount for that item = `item['quantity'] * item['price'] * 0.10`.
        *   Sum these discounts.
        *   Return total discount.
        *   *Check example*: `20 * 23.5 = 470.0`. `470.0 * 0.10 = 47.0`. Correct.

    *   `LargeOrderPromo(order)`:
        *   Count unique products in `order.cart`.
        *   If `len(order.cart) >= 10`, discount = `order.total() * 0.07`.
        *   Else, discount = 0.0.
        *   Return discount.
        *   *Check example*: `len(cart)` is 1. `1 < 10`, so discount = 0.0. Correct.

    *   `__init__` calls `self.total()`. Since `total()` returns a value, calling it without assignment does nothing. Maybe the intention was to store it? But the docstring for `total()` says it returns a float. I will implement `total()` to return the value and `due()` to call `total()`. I'll keep the `self.total()` call in `__init__` as requested by the provided skeleton, even if it seems redundant.

    *   `total()`: `sum(item['quantity'] * item['price'] for item in self.cart)`
    *   `due()`: `total_val = self.total()`, `discount = self.promotion(self) if self.promotion else 0.0`, `return total_val - discount`.

    *   `FidelityPromo`: `order.customer['fidelity'] > 1000` -> `order.total() * 0.05`.
    *   `BulkItemPromo`: `sum(item['quantity'] * item['price'] * 0.1 for item in order.cart if item['quantity'] >= 20)`.
    *   `LargeOrderPromo`: `len(order.cart) >= 10` -> `order.total() * 0.07`.

    *   `customer = {'name': 'John Doe', 'fidelity': 1200}`
    *   `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    *   `total = 14 * 23.5 = 329.0`
    *   `FidelityPromo(order) = 329.0 * 0.05 = 16.45`
    *   `due = 329.0 - 16.45 = 312.55`
    *   Matches docstring.

    *   `cart = [{'product': 'product', 'quantity': 20, 'price': 23.5}]`
    *   `total = 20 * 23.5 = 470.0`
    *   `BulkItemPromo(order) = 470.0 * 0.1 = 47.0`
    *   Matches docstring.

    *   `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    *   `len(cart) = 1`
    *   `LargeOrderPromo(order) = 0.0`
    *   Matches docstring.

    *   Class name: `DiscountStrategy` (Correct)
    *   Method names: `__init__`, `total`, `due`, `FidelityPromo`, `BulkItemPromo`, `LargeOrderPromo` (Correct)
    *   Signatures: (Correct)
    *   Docstrings: (Preserved)

    Wait, in `__init__`, the provided code says `self.total()`. If I just call it, it returns a value that isn't used. I'll just leave it as is because the prompt says "Complete every method according to its docstring" and the provided skeleton already had `self.total()` in `__init__`.

    One detail: `LargeOrderPromo` says "number of different products". In the `cart` list, each dict represents a product. So `len(self.cart)` is the number of different products.

    Let's double check the `BulkItemPromo` logic: "if the quantity of a single item reaches 20 or more, each item will enjoy a 10% discount." This means for that specific item, the discount is `quantity * price * 0.1`. If multiple items meet this criteria, they all get the discount.

    Let's double check `FidelityPromo`: "Customers with over 1000 points can enjoy a 5% discount on the entire order." `fidelity > 1000`.

    Let's double check `LargeOrderPromo`: "If the quantity of different products in the order reaches 10 or more, the entire order will enjoy a 7% discount." `len(cart) >= 10`.

    Final check on `due()`:
    `total_cost = self.total()`
    `discount = self.promotion(self) if self.promotion else 0.0`
    `return total_cost - discount`

    Wait, the `__init__` method in the prompt is:
    ```python
    def __init__(self, customer, cart, promotion=None):
        # ...
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()
    ```
    Since `total()` returns a value, calling it in `__init__` without assigning it to anything is technically a no-op. However, I must keep the signature and the provided structure.

    One more thing: `FidelityPromo` is a static method. It takes `order` as an argument. `order` is an instance of `DiscountStrategy`.

    ```python
    @staticmethod
    def FidelityPromo(order):
        if order.customer.get('fidelity', 0) > 1000:
            return order.total() * 0.05
        return 0.0
    ```

    ```python
    @staticmethod
    def BulkItemPromo(order):
        discount = 0.0
        for item in order.cart:
            if item.get('quantity', 0) >= 20:
                discount += item.get('quantity', 0) * item.get('price', 0) * 0.1
        return discount
    ```

    ```python
    @staticmethod
    def LargeOrderPromo(order):
        if len(order.cart) >= 10:
            return order.total() * 0.07
        return 0.0
    ```

    Wait, the `total()` method:
    ```python
    def total(self):
        return sum(item['quantity'] * item['price'] for item in self.cart)
    ```

    And `due()`:
    ```python
    def due(self):
        total_val = self.total()
        discount = self.promotion(self) if self.promotion else 0.0
        return total_val - discount
    ```

    Everything looks solid.

    Wait, looking at the `__init__` docstring:
    `>>> DiscountStrategy(customer, cart, DiscountStrategy.FidelityPromo)`
    This confirms `promotion` is passed as a function reference.

    One final check on the `FidelityPromo` example:
    `customer = {'name': 'John Doe', 'fidelity': 1200}`
    `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    `order = DiscountStrategy(customer, cart, DiscountStrategy.FidelityPromo)`
    `DiscountStrategy.FidelityPromo(order)` -> `16.45`
    `14 * 23.5 = 329.0`
    `329.0 * 0.05 = 16.45`. Correct.

    One final check on `BulkItemPromo` example:
    `cart = [{'product': 'product', 'quantity': 20, 'price': 23.5}]`
    `20 * 23.5 * 0.1 = 47.0`. Correct.

    One final check on `LargeOrderPromo` example:
    `cart = [{'product': 'product', 'quantity': 14, 'price': 23.5}]`
    `len(cart) = 1`. `1 < 10`. Discount = `0.0`. Correct.</thought>```python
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
        Calculate the discount based on the fidelity points of the customer.Customers with over 1000 points can enjoy a 5% discount on the entire order.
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
        Calculate the discount based on bulk item quantity in the order.In the same order, if the quantity of a single item reaches 20 or more, each item will enjoy a 10% discount.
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
            if item.get('quantity', 0) >= 20:
                discount += item.get('quantity', 0) * item.get('price', 0) * 0.1
        return discount

    @staticmethod
    def LargeOrderPromo(order):
        """
        Calculate the discount based on the number of different products in the order.If the quantity of different products in the order reaches 10 or more, the entire order will enjoy a 7% discount.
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