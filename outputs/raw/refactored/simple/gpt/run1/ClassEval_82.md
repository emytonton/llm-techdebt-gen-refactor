```python
from typing import Dict, List, Tuple, Union

StockDict = Dict[str, Union[str, float]]


class StockPortfolioTracker:
    """
    A class to track a stock portfolio including cash balance, stock holdings,
    and operations to buy, sell, and evaluate the portfolio.
    """

    def __init__(self, cash_balance: float) -> None:
        """
        Initialize the tracker with a starting cash balance and an empty portfolio.

        :param cash_balance: Initial cash balance.
        """
        self.portfolio: List[StockDict] = []
        self.cash_balance: float = cash_balance

    def add_stock(self, stock: StockDict) -> None:
        """
        Add a stock to the portfolio.

        :param stock: A dictionary with keys "name", "price", and "quantity".
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.add_stock({"name": "AAPL", "price": 150.0, "quantity": 10})
        >>> tracker.portfolio
        [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        """
        self.portfolio.append(stock)

    def remove_stock(self, stock: StockDict) -> bool:
        """
        Remove a stock from the portfolio.

        :param stock: A dictionary with keys "name", "price", and "quantity".
        :return: True if the stock was found and removed, False otherwise.
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.portfolio = [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        >>> tracker.remove_stock({"name": "AAPL", "price": 150.0, "quantity": 10})
        True
        >>> tracker.portfolio
        []
        """
        try:
            self.portfolio.remove(stock)
            return True
        except ValueError:
            return False

    def buy_stock(self, stock: StockDict) -> bool:
        """
        Buy a stock and add it to the portfolio if sufficient cash is available.

        :param stock: A dictionary with keys "name", "price", and "quantity".
        :return: True if the stock was bought successfully, False if cash balance is insufficient.
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.buy_stock({"name": "AAPL", "price": 150.0, "quantity": 10})
        True
        >>> tracker.portfolio
        [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        """
        cost = self._get_stock_value(stock)
        if cost <= self.cash_balance:
            self.cash_balance -= cost
            self.portfolio.append(stock)
            return True
        return False

    def sell_stock(self, stock: StockDict) -> bool:
        """
        Sell a stock, remove it from the portfolio, and add the proceeds to cash balance.

        :param stock: A dictionary with keys "name", "price", and "quantity".
        :return: True if the stock was found and sold, False otherwise.
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.portfolio = [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        >>> tracker.sell_stock({"name": "AAPL", "price": 150.0, "quantity": 10})
        True
        >>> tracker.portfolio
        []
        """
        for i, s in enumerate(self.portfolio):
            if s == stock:
                self.portfolio.pop(i)
                self.cash_balance += self._get_stock_value(stock)
                return True
        return False

    def calculate_portfolio_value(self) -> float:
        """
        Calculate the total value of the portfolio (cash + stock holdings).

        :return: Total portfolio value as a float.
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.portfolio = [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        >>> tracker.calculate_portfolio_value()
        11500.0
        """
        total = self.cash_balance
        for stock in self.portfolio:
            total += self._get_stock_value(stock)
        return total

    def get_portfolio_summary(self) -> Tuple[float, List[Dict[str, float]]]:
        """
        Get a summary of the portfolio.

        :return: A tuple of (total portfolio value, list of dicts with keys "name" and "value").
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.portfolio = [{'name': 'AAPL', 'price': 150.0, 'quantity': 10}]
        >>> tracker.get_portfolio_summary()
        (11500.0, [{'name': 'AAPL', 'value': 1500.0}])
        """
        total_value = self.calculate_portfolio_value()
        summary_list = [
            {"name": stock["name"], "value": self._get_stock_value(stock)}
            for stock in self.portfolio
        ]
        return (total_value, summary_list)

    def get_stock_value(self, stock: StockDict) -> float:
        """
        Get the value of a single stock holding.

        :param stock: A dictionary with keys "name", "price", and "quantity".
        :return: The value of the stock (price * quantity).
        >>> tracker = StockPortfolioTracker(10000.0)
        >>> tracker.get_stock_value({"name": "AAPL", "price": 150.0, "quantity": 10})
        1500.0
        """
        return self._get_stock_value(stock)

    def _get_stock_value(self, stock: StockDict) -> float:
        """
        Helper method to calculate the value of a stock dictionary.

        :param stock: A dictionary with keys "price" and "quantity".
        :return: The value of the stock (price * quantity).
        """
        return stock["price"] * stock["quantity"]
```