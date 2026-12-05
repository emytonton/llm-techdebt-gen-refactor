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
        self.expr = "".join([char for char in self.expr if char in self.left_brackets or char in self.right_brackets])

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
        
        # Map right brackets to their corresponding left brackets for easy lookup
        mapping = {")": "(", "}": "{", "]": "["}
        
        for char in self.expr:
            if char in self.left_brackets:
                # Push opening brackets onto the stack
                self.stack.append(char)
            elif char in self.right_brackets:
                # If we encounter a closing bracket but the stack is empty, it's unbalanced
                if not self.stack:
                    return False
                
                # Pop the top element and check if it matches the current closing bracket
                top_element = self.stack.pop()
                if top_element != mapping[char]:
                    return False
        
        # If the stack is empty, all brackets were matched correctly
        return len(self.stack) == 0
