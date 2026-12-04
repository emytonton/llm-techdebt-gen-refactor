```python
class BalancedBrackets:
    """
    This is a class that checks for bracket matching
    """

    def __init__(self, expr):
        """
        Initializes the class with an expression.
        :param expr: The expression to check for balanced brackets,str.
        """
        self.stack = []
        self.left_brackets = ["(", "{", "["]
        self.right_brackets = [")", "}", "]"]
        self.expr = expr

    def clear_expr(self):
        """
        Clears the expression of all characters that are not brackets.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.clear_expr()
        >>> b.expr
        '()'
        """
        # Keep only characters that are in left_brackets or right_brackets
        brackets_set = set(self.left_brackets + self.right_brackets)
        self.expr = ''.join(ch for ch in self.expr if ch in brackets_set)

    def check_balanced_brackets(self):
        """
        Checks if the expression has balanced brackets.
        :return: True if the expression has balanced brackets, False otherwise.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.check_balanced_brackets()
        True
        """
        # Mapping from right bracket to corresponding left bracket
        bracket_map = {')': '(', '}': '{', ']': '['}
        stack = []
        for ch in self.expr:
            if ch in self.left_brackets:
                stack.append(ch)
            elif ch in self.right_brackets:
                if not stack:
                    return False
                if stack.pop() != bracket_map[ch]:
                    return False
            # ignore any other characters (though clear_expr should have removed them)
        return len(stack) == 0
```