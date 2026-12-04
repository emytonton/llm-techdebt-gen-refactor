```python
import random
import re

class TwentyFourPointGame:
    """
    A game of twenty-four points that generates four numbers and checks
    whether a player's mathematical expression evaluates to 24 using those numbers.
    """

    TARGET_VALUE = 24.0
    ALLOWED_EXPRESSION_PATTERN = re.compile(r'^[\d\+\-\*\/\(\)\.\s]+$')
    NUMBER_PATTERN = re.compile(r'\d+')

    def __init__(self) -> None:
        self.nums = []
        self._generate_cards()

    def _generate_cards(self) -> None:
        """Generate random numbers between 1 and 9 for the cards."""
        self.nums = [random.randint(1, 9) for _ in range(4)]

    def get_my_cards(self) -> list[int]:
        """
        Get a list of four random numbers between 1 and 9 representing the player's cards.
        :return: list of integers, representing the player's cards
        >>> game = TwentyFourPointGame()
        >>> game.get_my_cards()
        """
        if not self.nums:
            self._generate_cards()
        return self.nums

    def answer(self, expression: str) -> bool:
        """
        Check if a given mathematical expression using the cards can evaluate to 24.
        :param expression: string, mathematical expression using the cards
        :return: bool, True if the expression evaluates to 24, False otherwise
        >>> game = TwentyFourPointGame()
        >>> game.nums = [4, 3, 6, 6]
        >>> ans = "4*3+6+6"
        >>> ret = game.answer(ans)
        True
        """
        used_nums = [int(x) for x in self.NUMBER_PATTERN.findall(expression)]
        
        if sorted(used_nums) != sorted(self.nums):
            return False
            
        return self.evaluate_expression(expression)

    def evaluate_expression(self, expression: str) -> bool:
        """
        Evaluate a mathematical expression and check if the result is 24.
        :param expression: string, mathematical expression
        :return: bool, True if the expression evaluates to 24, False otherwise
        >>> game = TwentyFourPointGame()
        >>> nums = [4, 3, 6, 6]
        >>> ans = "4*3+6+6"
        >>> ret = game.evaluate_expression(ans)
        True
        """
        if not self.ALLOWED_EXPRESSION_PATTERN.match(expression):
            return False

        try:
            result = eval(expression)
            return abs(result - self.TARGET_VALUE) < 1e-6
        except Exception:
            return False
```