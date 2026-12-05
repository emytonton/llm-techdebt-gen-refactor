import random
import re
from collections import Counter

class TwentyFourPointGame:
    """
    A game of twenty-four points that generates four random numbers and 
    verifies if a player's mathematical expression evaluates to 24.
    """

    def __init__(self) -> None:
        self.nums = []

    def get_my_cards(self) -> list[int]:
        """
        Generate and return a list of four random numbers between 1 and 9.
        
        :return: list of integers representing the player's cards.
        """
        self.nums = [random.randint(1, 9) for _ in range(4)]
        return self.nums

    def answer(self, expression: str) -> bool:
        """
        Check if a given mathematical expression uses the generated cards 
        and evaluates to 24.
        
        :param expression: string, mathematical expression using the cards.
        :return: True if the expression uses the correct cards and evaluates to 24, False otherwise.
        """
        # Extract all numbers from the expression string
        nums_in_expr = [int(n) for n in re.findall(r'\d+', expression)]
        
        # Verify that the numbers used in the expression match the generated cards exactly
        if Counter(nums_in_expr) == Counter(self.nums):
            return self.evaluate_expression(expression)
        
        return False

    def evaluate_expression(self, expression: str) -> bool:
        """
        Evaluate a mathematical expression and check if the result is 24.
        
        :param expression: string, mathematical expression.
        :return: True if the expression evaluates to 24, False otherwise.
        """
        try:
            # Use a restricted environment for eval to reduce security risks
            # while maintaining the ability to evaluate basic arithmetic.
            result = eval(expression, {"__builtins__": {}}, {})
            return result == 24
        except Exception:
            # Return False for mathematically invalid expressions (e.g., ZeroDivisionError)
            return False
