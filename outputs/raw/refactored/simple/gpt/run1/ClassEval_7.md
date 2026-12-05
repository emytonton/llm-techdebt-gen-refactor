```python
class BalancedBrackets:
    """
    This is a class that checks for bracket matching
    """

    # Class constants for bracket definitions
    LEFT_BRACKETS = ("(", "{", "[")
    RIGHT_BRACKETS = (")", "}", "]")
    BRACKETS_SET = set(LEFT_BRACKETS + RIGHT_BRACKETS)
    BRACKET_MAP = {")": "(", "}": "{", "]": "["}

    def __init__(self, expr):
        """
        Initializes the class with an expression.
        :param expr: The expression to check for balanced brackets, str.
        """
        self.expr = expr

    def clear_expr(self):
        """
        Clears the expression of all characters that are not brackets.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.clear_expr()
        >>> b.expr
        '()'
        """
        self.expr = ''.join(ch for ch in self.expr if ch in self.BRACKETS_SET)

    def check_balanced_brackets(self):
        """
        Checks if the expression has balanced brackets.
        :return: True if the expression has balanced brackets, False otherwise.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.check_balanced_brackets()
        True
        """
        stack = []
        for ch in self.expr:
            if ch in self.LEFT_BRACKETS:
                stack.append(ch)
            elif ch in self.RIGHT_BRACKETS:
                if not stack:
                    return False
                if stack.pop() != self.BRACKET_MAP[ch]:
                    return False
            # ignore any other characters (though clear_expr should have removed them)
        return len(stack) == 0
```