```python
class BankAccount:
    """
    A bank account system that supports depositing money, withdrawing money,
    viewing the balance, and transferring money between accounts.
    """

    def __init__(self, balance: int = 0):
        """
        Initializes a bank account object with an initial balance (default is 0).
        """
        self.balance = balance

    @staticmethod
    def _validate_amount(amount: int) -> None:
        """Validates that the transaction amount is non-negative."""
        if amount < 0:
            raise ValueError("Invalid amount")

    def _validate_sufficient_funds(self, amount: int) -> None:
        """Validates that the account has enough balance for the operation."""
        self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient balance.")

    def deposit(self, amount: int) -> int:
        """
        Deposits a certain amount into the account, increasing the account balance, 
        and returns the current account balance.
        """
        self._validate_amount(amount)
        self.balance += amount
        return self.balance

    def withdraw(self, amount: int) -> int:
        """
        Withdraws a certain amount from the account, decreasing the account balance, 
        and returns the current account balance.
        """
        self._validate_sufficient_funds(amount)
        self.balance -= amount
        return self.balance

    def view_balance(self) -> int:
        """
        Returns the account balance.
        """
        return self.balance

    def transfer(self, other_account: 'BankAccount', amount: int) -> None:
        """
        Transfers a certain amount from the current account to another account.
        
        >>> account1 = BankAccount()
        >>> account2 = BankAccount()
        >>> account1.deposit(1000)
        >>> account1.transfer(account2, 300)
        """
        self._validate_sufficient_funds(amount)
        self.withdraw(amount)
        other_account.deposit(amount)
```