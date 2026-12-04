```python
import random
import re
from typing import List


class TwentyFourPointGame:
    """
    A game of Twenty-Four Points: generate four numbers (1-9) and check if a player's
    mathematical expression using those numbers evaluates to 24.
    """

    # Game constants
    TARGET_VALUE = 24
    FLOAT_TOLERANCE = 1e-9
    CARD_COUNT = 4
    MIN_CARD_VALUE = 1
    MAX_CARD_VALUE = 9

    # Pre-compiled regex for performance
    _NUMBER_PATTERN = re.compile(r'\d+')

    def __init__(self) -> None:
        """Initialize the game with an empty set of cards."""
        self.nums: List[int] = []

    def _generate_cards(self) -> List[int]:
        """
        Generate four random integers between MIN_CARD_VALUE and MAX_CARD_VALUE.

        :return: List of four integers representing the new cards.
        """
        self.nums = [
            random.randint(self.MIN_CARD_VALUE, self.MAX_CARD_VALUE)
            for _ in range(self.CARD_COUNT)
        ]
        return self.nums

    def get_my_cards(self) -> List[int]:
        """
        Get a new list of four random cards for the player.

        :return: List of four integers (each between 1 and 9).
        >>> game = TwentyFourPointGame()
        >>> cards = game.get_my_cards()
        >>> len(cards) == 4 and all(1 <= c <= 9 for c in cards)
        True
        """
        return self._generate_cards()

    def answer(self, expression: str) -> bool:
        """
        Check if the given expression uses the current cards exactly once and evaluates to 24.

        :param expression: A mathematical expression string (e.g., "4*3+6+6").
        :return: True if the expression is valid and equals 24, False otherwise.
        >>> game = TwentyFourPointGame()
        >>> game.nums = [4, 3, 6, 6]
        >>> game.answer("4*3+6+6")
        True
        >>> game.answer("4+3+6+6")  # 19 != 24
        False
        >>> game.answer("4*3+6+7")  # uses invalid number 7
        False
        """
        if not self._uses_cards_exactly_once(expression):
            return False
        return self.evaluate_expression(expression)

    def _uses_cards_exactly_once(self, expression: str) -> bool:
        """
        Validate that the expression contains exactly the current cards, each used once.

        :param expression: The expression string to validate.
        :return: True if the numbers in the expression match the current cards (order irrelevant).
        """
        numbers_in_expr = [int(match) for match in self._NUMBER_PATTERN.findall(expression)]
        return sorted(numbers_in_expr) == sorted(self.nums)

    def evaluate_expression(self, expression: str) -> bool:
        """
        Evaluate a mathematical expression and check if the result equals 24 (within tolerance).

        :param expression: A mathematical expression string.
        :return: True if evaluation succeeds and result is 24, False otherwise.
        >>> game = TwentyFourPointGame()
        >>> game.evaluate_expression("4*3+6+6")
        True
        >>> game.evaluate_expression("4+3+6+6")
        False
        >>> game.evaluate_expression("1/0")  # Division by zero
        False
        >>> game.evaluate_expression("invalid")
        False
        """
        try:
            # Evaluate in a restricted environment: no builtins, no globals/locals
            result = eval(expression, {"__builtins__": None}, {})
        except Exception:
            return False

        return abs(result - self.TARGET_VALUE) < self.FLOAT_TOLERANCE
```