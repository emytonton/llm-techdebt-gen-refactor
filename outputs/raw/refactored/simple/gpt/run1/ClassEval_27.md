```python
from typing import Dict, List, Optional


class CurrencyConverter:
    """
    A class for currency conversion supporting conversion between different currencies,
    retrieving supported currencies, adding new currency rates, and updating existing rates.

    Exchange rates are stored relative to USD (base currency).
    """

    # Default exchange rates relative to USD
    _DEFAULT_RATES: Dict[str, float] = {
        'USD': 1.0,
        'EUR': 0.85,
        'GBP': 0.72,
        'JPY': 110.15,
        'CAD': 1.23,
        'AUD': 1.34,
        'CNY': 6.40,
    }

    def __init__(self) -> None:
        """Initialize the converter with default exchange rates."""
        # Use a copy to prevent external mutation of the class constant
        self._rates: Dict[str, float] = self._DEFAULT_RATES.copy()

    def convert(self, amount: float, from_currency: str, to_currency: str) -> float:
        """
        Convert an amount from one currency to another.

        :param amount: The amount to convert.
        :param from_currency: Source currency code (e.g., 'EUR').
        :param to_currency: Target currency code (e.g., 'USD').
        :return: The converted amount in the target currency.
        :raises ValueError: If either currency is not supported.
        >>> cc = CurrencyConverter()
        >>> cc.convert(64, 'CNY', 'USD')
        10.0
        """
        self._validate_currency(from_currency)
        self._validate_currency(to_currency)

        # Convert source amount to USD (base), then to target currency
        amount_in_usd = amount / self._rates[from_currency]
        converted_amount = amount_in_usd * self._rates[to_currency]
        return converted_amount

    def get_supported_currencies(self) -> List[str]:
        """
        Return a list of all supported currency codes.

        :return: List of supported currency codes.
        >>> cc = CurrencyConverter()
        >>> cc.get_supported_currencies()
        ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'CNY']
        """
        # Return a sorted copy for consistent ordering and encapsulation
        return sorted(self._rates.keys())

    def add_currency_rate(self, currency: str, rate: float) -> Optional[bool]:
        """
        Add a new currency with its exchange rate.

        :param currency: Currency code to add (e.g., 'KRW').
        :param rate: Exchange rate relative to USD (must be positive).
        :return: None if successful, False if currency already exists.
        :raises ValueError: If rate is not positive.
        >>> cc = CurrencyConverter()
        >>> cc.add_currency_rate('KRW', 1308.84) is None
        True
        >>> 'KRW' in cc.get_supported_currencies()
        True
        """
        if currency in self._rates:
            return False

        self._validate_rate(rate)
        self._rates[currency] = rate
        return None

    def update_currency_rate(self, currency: str, new_rate: float) -> Optional[bool]:
        """
        Update the exchange rate for an existing currency.

        :param currency: Currency code to update.
        :param new_rate: New exchange rate relative to USD (must be positive).
        :return: None if successful, False if currency does not exist.
        :raises ValueError: If rate is not positive.
        >>> cc = CurrencyConverter()
        >>> cc.update_currency_rate('CNY', 7.18) is None
        True
        >>> cc._rates['CNY']
        7.18
        """
        if currency not in self._rates:
            return False

        self._validate_rate(new_rate)
        self._rates[currency] = new_rate
        return None

    # --- Private helper methods ---

    def _validate_currency(self, currency: str) -> None:
        """Raise ValueError if currency is not supported."""
        if currency not in self._rates:
            raise ValueError(f"Unsupported currency: {currency}")

    @staticmethod
    def _validate_rate(rate: float) -> None:
        """Raise ValueError if rate is not a positive number."""
        if not isinstance(rate, (int, float)) or rate <= 0:
            raise ValueError("Exchange rate must be a positive number")
```