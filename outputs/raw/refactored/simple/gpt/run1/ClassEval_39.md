```python
from collections import deque
from decimal import Decimal
from typing import Deque, List


class ExpressionCalculator:
    """
    This is a class in Python that can perform calculations with basic arithmetic operations,
    including addition, subtraction, multiplication, division, and modulo.
    """

    # Operator precedence (higher number means higher precedence)
    OPERATOR_PRECEDENCE = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '%': 1,
        '(': 0,
        ')': 3,  # Not used in precedence comparison, but included for completeness
    }

    # Set of all supported operators for quick membership checks
    OPERATORS = {'+', '-', '*', '/', '(', ')', '%'}

    def __init__(self):
        """
        Initialize the expression calculator
        """
        self.postfix_stack: Deque[str] = deque()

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
        stack: List[Decimal] = []
        for token in self.postfix_stack:
            if token.isdigit():
                stack.append(Decimal(token))
            else:
                second = stack.pop()
                first = stack.pop()
                result = self._calculate(str(first), str(second), token)
                stack.append(result)
        return float(stack[0]) if stack else 0.0

    def prepare(self, expression: str) -> None:
        """
        Prepare the infix expression for conversion to postfix notation
        :param expression: string, the infix expression to be prepared
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.prepare("2+3*4")
        expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']
        """
        output: List[str] = []
        op_stack: List[str] = []
        for char in expression:
            if char.isdigit():
                output.append(char)
            elif char == '(':
                op_stack.append(char)
            elif char == ')':
                while op_stack and op_stack[-1] != '(':
                    output.append(op_stack.pop())
                if op_stack and op_stack[-1] == '(':
                    op_stack.pop()
            else:  # operator
                while op_stack and op_stack[-1] != '(' and self.compare(op_stack[-1], char):
                    output.append(op_stack.pop())
                op_stack.append(char)
        while op_stack:
            output.append(op_stack.pop())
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
        return c in ExpressionCalculator.OPERATORS

    def compare(self, cur: str, peek: str) -> bool:
        """
        Compare the precedence of two operators
        :param cur: string, the current operator (on the stack)
        :param peek: string, the incoming operator
        :return: bool, True if the current operator has higher or equal precedence, False otherwise
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.compare("+", "-")
        True
        """
        cur_pri = self.OPERATOR_PRECEDENCE[cur]
        peek_pri = self.OPERATOR_PRECEDENCE[peek]
        return cur_pri >= peek_pri

    @staticmethod
    def _calculate(first_value: str, second_value: str, current_op: str) -> Decimal:
        """
        Perform the mathematical calculation based on the given operands and operator
        :param first_value: string, the first operand
        :param second_value: string, the second operand
        :param current_op: string, the operator
        :return: decimal.Decimal, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator._calculate("2", "3", "+")
        Decimal('5')
        """
        a = Decimal(first_value)
        b = Decimal(second_value)
        operations = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y,
            '%': lambda x, y: x % y,
        }
        if current_op in operations:
            return operations[current_op](a, b)
        raise ValueError(f"Unknown operator: {current_op}")

    @staticmethod
    def transform(expression: str) -> str:
        """
        Transform the infix expression to a format suitable for conversion
        :param expression: string, the infix expression to be transformed
        :return: string, the transformed expression
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.transform("2 + 3 * 4")
        "2+3*4"
        """
        return expression.replace(" ", "")
```