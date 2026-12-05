class BalancedBrackets:
    """
    This is a class that checks for bracket matching
    """

    # Class constants to avoid recreating sets and dictionaries for every instance
    _BRACKET_MAP = {")": "(", "}": "{", "]": "["}
    _LEFT_BRACKETS = set(_BRACKET_MAP.values())
    _RIGHT_BRACKETS = set(_BRACKET_MAP.keys())
    _ALL_BRACKETS = _LEFT_BRACKETS | _RIGHT_BRACKETS

    def __init__(self, expr):
        """
        Initializes the class with an expression.
        :param expr: The expression to check for balanced brackets, str.
        """
        self.expr = expr
        self.stack = []

    def clear_expr(self):
        """
        Clears the expression of all characters that are not brackets.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.clear_expr()
        >>> b.expr
        '()'
        """
        self.expr = "".join(char for char in self.expr if char in self._ALL_BRACKETS)

    def check_balanced_brackets(self):
        """
        Checks if the expression has balanced brackets.
        :return: True if the expression has balanced brackets, False otherwise.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.check_balanced_brackets()
        True
        """
        # Reset the stack to ensure the method is idempotent
        self.stack = []

        for char in self.expr:
            if char in self._LEFT_BRACKETS:
                self.stack.append(char)
            elif char in self._RIGHT_BRACKETS:
                # If stack is empty or top of stack doesn't match the closing bracket
                if not self.stack or self.stack.pop() != self._BRACKET_MAP[char]:
                    return False

        # If the stack is empty, all brackets were matched correctly
        return not self.stack
