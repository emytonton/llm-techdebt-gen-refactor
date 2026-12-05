```python
class BalancedBrackets:
    """
    This is a class that checks for bracket matching
    """

    BRACKET_PAIRS = {")": "(", "}": "{", "]": "["}
    LEFT_BRACKETS = set(BRACKET_PAIRS.values())
    RIGHT_BRACKETS = set(BRACKET_PAIRS.keys())
    ALL_BRACKETS = LEFT_BRACKETS | RIGHT_BRACKETS

    def __init__(self, expr):
        """
        Initializes the class with an expression.
        :param expr: The expression to check for balanced brackets,str.
        """
        self.stack = []
        self.expr = expr

    def clear_expr(self):
        """
        Clears the expression of all characters that are not brackets.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.clear_expr()
        >>> b.expr
        '()'

        """
        self.expr = "".join([char for char in self.expr if char in self.ALL_BRACKETS])

    def check_balanced_brackets(self):
        """
        Checks if the expression has balanced brackets.
        :return: True if the expression has balanced brackets, False otherwise.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.check_balanced_brackets()
        True

        """
        self.clear_expr()
        self.stack = []

        for char in self.expr:
            if char in self.LEFT_BRACKETS:
                self.stack.append(char)
            elif char in self.RIGHT_BRACKETS:
                if not self.stack or self.stack.pop() != self.BRACKET_PAIRS[char]:
                    return False

        return not self.stack
```