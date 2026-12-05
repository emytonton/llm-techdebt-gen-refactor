```python
from collections import deque
from typing import List, Union


class ExpressionCalculator:
    """
    This is a class in Python that can perform calculations with basic arithmetic operations,
    including addition, subtraction, multiplication, division, and modulo.
    """

    def __init__(self):
        """
        Initialize the expression calculator
        """
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]
        # Standard precedence for binary operators (higher value means higher precedence)
        self._precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2}

    def calculate(self, expression: str) -> float:
        """
        Calculate the result of the given infix expression
        :param expression: string, the infix expression to be calculated
        :return: float, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.calculate("2 + 3 * 4")
        14.0
        """
        transformed = self.transform(expression)
        self.prepare(transformed)
        return self._evaluate_postfix()

    def prepare(self, expression: str) -> None:
        """
        Prepare the infix expression for conversion to postfix notation
        :param expression: string, the infix expression to be prepared (without spaces)
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.prepare("2+3*4")
        >>> expression_calculator.postfix_stack
        deque(['2', '3', '4', '*', '+'])
        """
        output: List[str] = []
        op_stack: List[str] = []
        i = 0
        n = len(expression)

        while i < n:
            ch = expression[i]
            if ch.isdigit():
                # Parse multi-digit number
                j = i
                while j < n and expression[j].isdigit():
                    j += 1
                output.append(expression[i:j])
                i = j
            elif ch == '(':
                op_stack.append(ch)
                i += 1
            elif ch == ')':
                while op_stack and op_stack[-1] != '(':
                    output.append(op_stack.pop())
                if not op_stack:
                    raise ValueError("Mismatched parentheses")
                op_stack.pop()  # Discard '('
                i += 1
            elif self.is_operator(ch):
                # While top of stack is an operator with higher or equal precedence
                while op_stack and op_stack[-1] != '(' and self.compare(op_stack[-1], ch):
                    output.append(op_stack.pop())
                op_stack.append(ch)
                i += 1
            else:
                # Ignore unknown characters (or raise error)
                i += 1

        while op_stack:
            op = op_stack.pop()
            if op == '(':
                raise ValueError("Mismatched parentheses")
            output.append(op)

        self.postfix_stack = deque(output)

    @staticmethod
    def is_operator(c: str) -> bool:
        """
        Check if a character is an operator in {'+', '-', '*', '/', '(', ')', '%'}
        :param c: string, the character to be checked
        :return: bool, True if the character is an operator, False otherwise
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.is_operator("+")
        True
        """
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur: str, peek: str) -> bool:
        """
        Compare the precedence of two operators
        :param cur: string, the current operator (incoming)
        :param peek: string, the operator at the top of the operator stack
        :return: bool, True if the current operator has higher or equal precedence, False otherwise
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.compare("+", "-")
        True
        """
        # Only binary operators are compared; parentheses are handled separately in prepare
        return self._precedence.get(cur, 0) >= self._precedence.get(peek, 0)

    @staticmethod
    def _calculate(first_value: str, second_value: str, current_op: str) -> float:
        """
        Perform the mathematical calculation based on the given operands and operator
        :param first_value: string, the first operand
        :param second_value: string, the second operand
        :param current_op: string, the operator
        :return: float, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator._calculate("2", "3", "+")
        5.0
        """
        a = float(first_value)
        b = float(second_value)
        if current_op == '+':
            return a + b
        elif current_op == '-':
            return a - b
        elif current_op == '*':
            return a * b
        elif current_op == '/':
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            return a / b
        elif current_op == '%':
            if b == 0:
                raise ZeroDivisionError("Modulo by zero")
            return a % b
        else:
            raise ValueError(f"Unsupported operator: {current_op}")

    @staticmethod
    def transform(expression: str) -> str:
        """
        Transform the infix expression to a format suitable for conversion
        :param expression: string, the infix expression to be transformed
        :return: string, the transformed expression (without spaces)
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.transform("2 + 3 * 4")
        '2+3*4'
        """
        return expression.replace(" ", "")

    def _evaluate_postfix(self) -> float:
        """
        Evaluate the postfix expression stored in self.postfix_stack
        :return: float, the result of the evaluation
        """
        stack: List[float] = []
        for token in self.postfix_stack:
            if token.lstrip('-').isdigit():  # token is a number (positive integer)
                stack.append(float(token))
            elif self.is_operator(token):
                if len(stack) < 2:
                    raise ValueError("Invalid postfix expression")
                second = stack.pop()
                first = stack.pop()
                result = self._calculate(str(first), str(second), token)
                stack.append(result)
            else:
                raise ValueError(f"Invalid token in postfix expression: {token}")
        if len(stack) != 1:
            raise ValueError("Invalid postfix expression")
        return stack[0]
```