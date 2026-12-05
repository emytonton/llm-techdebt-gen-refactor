```python
class DiscountStrategy:
    """
    Applies different discount strategies based on customer fidelity, bulk items, or large orders.
    """

    def __init__(self, customer: dict, cart: list[dict], promotion: callable = None):
        """
        Initialize the DiscountStrategy with customer information, a cart of items, and an optional promotion.

        :param customer: dict, customer information including 'fidelity' points
        :param cart: list of dicts, each with 'product', 'quantity', and 'price'
        :param promotion: callable, optional promotion function to apply to the order
        """
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self._total = self._calculate_total()

    def _calculate_total(self) -> float:
        """Calculate the total cost of items in the cart."""
        return sum(item['quantity'] * item['price'] for item in self.cart)

    def total(self) -> float:
        """
        Return the total cost of items in the cart.

        :return: float, total cost of items
        """
        return self._total

    def due(self) -> float:
        """
        Calculate the final amount to be paid after applying the discount.

        :return: float, final amount to be paid
        """
        if self.promotion is None:
            return self._total
        discount = self.promotion(self)
        return self._total - discount

    @staticmethod
    def FidelityPromo(order: 'DiscountStrategy') -> float:
        """
        Calculate discount for customers with over 1000 fidelity points (5% off entire order).

        :param order: DiscountStrategy instance to apply discount to
        :return: float, discount amount
        """
        if order.customer['fidelity'] > 1000:
            return order.total() * 0.05
        return 0.0

    @staticmethod
    def BulkItemPromo(order: 'DiscountStrategy') -> float:
        """
        Calculate discount for items with quantity >= 20 (10% off each qualifying item).

        :param order: DiscountStrategy instance to apply discount to
        :return: float, discount amount
        """
        discount = 0.0
        for item in order.cart:
            if item['quantity'] >= 20:
                discount += item['quantity'] * item['price'] * 0.1
        return discount

    @staticmethod
    def LargeOrderPromo(order: 'DiscountStrategy') -> float:
        """
        Calculate discount for orders with 10 or more distinct products (7% off entire order).

        :param order: DiscountStrategy instance to apply discount to
        :return: float, discount amount
        """
        distinct_products = {item['product'] for item in order.cart}
        if len(distinct_products) >= 10:
            return order.total() * 0.07
        return 0.0
```