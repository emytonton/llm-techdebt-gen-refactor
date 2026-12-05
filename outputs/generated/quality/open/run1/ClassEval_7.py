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
        all_brackets = self.left_brackets + self.right_brackets
        self.expr = "".join(char for char in self.expr if char in all_brackets)

    def check_balanced_brackets(self):
        """
        Checks if the expression has balanced brackets.
        :return: True if the expression has balanced brackets, False otherwise.
        >>> b = BalancedBrackets("a(b)c")
        >>> b.check_balanced_brackets()
        True

        """
        self.clear_expr()
        self.stack = []  # Reset stack to ensure a clean state for the check

        # Map right brackets to their corresponding left brackets for O(1) lookup
        bracket_map = dict(zip(self.right_brackets, self.left_brackets))

        for char in self.expr:
            if char in self.left_brackets:
                self.stack.append(char)
            elif char in self.right_brackets:
                # If stack is empty or the top of the stack doesn't match the bracket
                if not self.stack or self.stack.pop() != bracket_map[char]:
                    return False

        return len(self.stack) == 0
