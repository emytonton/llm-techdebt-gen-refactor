from typing import List, Optional

class CurrencyConverter:
    """
    A class for currency conversion that supports converting amounts between different currencies,
    retrieving supported currencies, and managing exchange rates.
    """

    # Default exchange rates relative to USD
    DEFAULT_RATES = {
        'USD': 1.0,
        'EUR': 0.85,
        'GBP': 0.72,
        'JPY': 110.15,
        'CAD': 1.23,
        'AUD': 1.34,
        'CNY': 6.40,
    }

    def __init__(self) -> None:
        """
        Initialize the exchange rates of the US dollar against various currencies.
        """
        self.rates = self.DEFAULT_RATES.copy()

    def convert(self, amount: float, from_currency: str, to_currency: str) -> float:
        """
        Convert the value of a given currency to another currency type.

        :param amount: float, The value of a given currency
        :param from_currency: string, source currency type
        :param to_currency: string, target currency type
        :return: float, value converted to another currency type
        >>> cc = CurrencyConverter()
        >>> cc.convert(64, 'CNY', 'USD')
        10.0
        """
        # Convert from source currency to USD, then from USD to target currency
        return (amount / self.rates[from_currency]) * self.rates[to_currency]

    def get_supported_currencies(self) -> List[str]:
        """
        Returns a list of supported currency types.

        :return: list, All supported currency types
        >>> cc = CurrencyConverter()
        >>> cc.get_supported_currencies()
        ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'CNY']
        """
        return list(self.rates.keys())

    def add_currency_rate(self, currency: str, rate: float) -> Optional[bool]:
        """
        Add a new supported currency type. Returns False if the currency type is already supported.

        :param currency: string, currency type to be added
        :param rate: float, exchange rate for this type of currency
        :return: None if successful, False if unsuccessful
        >>> cc = CurrencyConverter()
        >>> cc.add_currency_rate('KRW', 1308.84)
        """
        if currency in self.rates:
            return False
        self.rates[currency] = rate
        return None

    def update_currency_rate(self, currency: str, new_rate: float) -> Optional[bool]:
        """
        Update the exchange rate for a certain currency. Returns False if the currency is not supported.

        :param currency: string, currency type to update
        :param new_rate: float, new exchange rate
        :return: None if successful, False if unsuccessful
        >>> cc = CurrencyConverter()
        >>> cc.update_currency_rate('CNY', 7.18)
        """
        if currency not in self.rates:
            return False
        self.rates[currency] = new_rate
        return None
