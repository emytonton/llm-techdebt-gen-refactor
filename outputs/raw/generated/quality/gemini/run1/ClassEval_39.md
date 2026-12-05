```python
from collections import deque
import decimal
import re


class ExpressionCalculator:
    """
    This is a class in Python that can perform calculations with basic arithmetic operations, including addition, subtraction, multiplication, division, and modulo.
    """

    def __init__(self):
        """
        Initialize the expression calculator
        """
        self.postfix_stack = deque()
        # Precedence mapping for operators: '+', '-', '*', '/', '%', '(', ')'
        self.operator_precedence = {
            '+': 1,
            '-': 1,
            '*': 2,
            '/': 2,
            '%': 2,
            '(': 0,
            ')': 0,
        }

    def calculate(self, expression):
        """
        Calculate the result of the given postfix expression
        :param expression: string, the postfix expression to be calculated
        :return: float, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.calculate("2 + 3 * 4")
        14.0

        """
        transformed = self.transform(expression)
        self.prepare(transformed)
        
        eval_stack = deque()
        while self.postfix_stack:
            token = self.postfix_stack.popleft()
            if not self.is_operator(token):
                eval_stack.append(token)
            else:
                if len(eval_stack) < 2:
                    raise ValueError("Invalid expression structure.")
                second_value = eval_stack.pop()
                first_value = eval_stack.pop()
                result = self._calculate(first_value, second_value, token)
                eval_stack.append(str(result))
                
        if len(eval_stack) != 1:
            raise ValueError("Invalid expression structure.")
        
        return float(eval_stack.pop())

    def prepare(self, expression):
        """
        Prepare the infix expression for conversion to postfix notation
        :param expression: string, the infix expression to be prepared
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.prepare("2+3*4")

        expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']
        """
        self.postfix_stack.clear()
        tokens = re.findall(r'\d+(?:\.\d+)?|[+\-*/%()]', expression)
        op_stack = deque()
        output = []

        for token in tokens:
            if not self.is_operator(token):
                output.append(token)
            elif token == '(':
                op_stack.append(token)
            elif token == ')':
                while op_stack and op_stack[-1] != '(':
                    output.append(op_stack.pop())
                if op_stack and op_stack[-1] == '(':
                    op_stack.pop()
            else:
                while op_stack and self.compare(token, op_stack[-1]):
                    output.append(op_stack.pop())
                op_stack.append(token)

        while op_stack:
            output.append(op_stack.pop())

        for item in output:
            self.postfix_stack.append(item)

    @staticmethod
    def is_operator(c):
        """
        Check if a character is an operator in {'+', '-', '*', '/', '(', ')', '%'}
        :param c: string, the character to be checked
        :return: bool, True if the character is an operator, False otherwise
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.is_operator("+")
        True

        """
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        """
        Compare the precedence of two operators
        :param cur: string, the current operator
        :param peek: string, the operator at the top of the operator stack
        :return: bool, True if the current operator has higher or equal precedence, False otherwise
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.compare("+", "-")
        True

        """
        cur_prec = self.operator_precedence.get(cur, 0)
        peek_prec = self.operator_precedence.get(peek, 0)
        
        if peek == '(' or cur == '(':
            return False
            
        return cur_prec <= peek_prec

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        """
        Perform the mathematical calculation based on the given operands and operator
        :param first_value: string, the first operand
        :param second_value: string, the second operand
        :param current_op: string, the operator
        :return: decimal.Decimal, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator._calculate("2", "3", "+")
        5.0

        """
        d1 = decimal.Decimal(str(first_value))
        d2 = decimal.Decimal(str(second_value))

        if current_op == '+':
            return d1 + d2
        elif current_op == '-':
            return d1 - d2
        elif current_op == '*':
            return d1 * d2
        elif current_op == '/':
            if d2 == 0:
                raise ZeroDivisionError("Division by zero.")
            return d1 / d2
        elif current_op == '%':
            if d2 == 0:
                raise ZeroDivisionError("Modulo by zero.")
            return d1 % d2
        else:
            raise ValueError(f"Unknown operator: {current_op}")

    @staticmethod
    def transform(expression):
        """
        Transform the infix expression to a format suitable for conversion
        :param expression: string, the infix expression to be transformed
        :return: string, the transformed expression
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.transform("2 + 3 * 4")
        "2+3*4"

        """
        return "".join(expression.split())
```