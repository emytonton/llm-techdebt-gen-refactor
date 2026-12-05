```python
class BankAccount:
    """
    A class representing a bank account system supporting deposits, withdrawals,
    balance viewing, and transfers between accounts.
    """

    def __init__(self, balance: int = 0) -> None:
        """
        Initialize a bank account with the given starting balance.

        :param balance: Initial account balance, defaults to 0.
        :raises ValueError: If initial balance is negative.
        """
        self._validate_non_negative(balance, "Initial balance cannot be negative")
        self.balance = balance

    def deposit(self, amount: int) -> int:
        """
        Deposit a positive amount into the account.

        :param amount: The amount to deposit.
        :return: The updated account balance.
        :raises ValueError: If amount is negative.
        """
        self._validate_non_negative(amount, "Invalid amount")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: int) -> int:
        """
        Withdraw a positive amount from the account.

        :param amount: The amount to withdraw.
        :return: The updated account balance.
        :raises ValueError: If amount is negative or exceeds the current balance.
        """
        self._validate_non_negative(amount, "Invalid amount")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        return self.balance

    def view_balance(self) -> int:
        """
        Return the current account balance.

        :return: The current balance.
        """
        return self.balance

    def transfer(self, other_account: "BankAccount", amount: int) -> None:
        """
        Transfer a positive amount from this account to another account.

        The transfer is atomic: if the withdrawal fails, the deposit is not attempted.

        :param other_account: The destination BankAccount instance.
        :param amount: The amount to transfer.
        :raises ValueError: If amount is negative or exceeds this account's balance.
        :raises TypeError: If other_account is not a BankAccount instance.
        """
        if not isinstance(other_account, BankAccount):
            raise TypeError("other_account must be a BankAccount instance")

        # Withdraw from this account (validates amount and balance)
        self.withdraw(amount)
        # Deposit into the other account (validates amount)
        other_account.deposit(amount)

    @staticmethod
    def _validate_non_negative(value: int, message: str) -> None:
        """
        Validate that a value is non-negative.

        :param value: The value to validate.
        :param message: Error message to raise if validation fails.
        :raises ValueError: If value is negative.
        """
        if value < 0:
            raise ValueError(message)
```