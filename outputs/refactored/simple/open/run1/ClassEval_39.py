import operator
import re
from collections import deque

class ExpressionCalculator:
    """
    This is a class in Python that can perform calculations with basic arithmetic operations, 
    including addition, subtraction, multiplication, division, and modulo.
    """

    # Precedence mapping for operators
    _PRIORITY = {'(': 0, '+': 1, '-': 1, '*': 2, '/': 2, '%': 2}
    
    # Operation mapping for calculations
    _OPERATIONS = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': lambda a, b: a / b if b != 0 else 0.0,
        '%': lambda a, b: a % b if b != 0 else 0.0,
    }

    def __init__(self):
        """
        Initialize the expression calculator
        """
        self.postfix_stack = deque()

    def calculate(self, expression):
        """
        Calculate the result of the given postfix expression
        :param expression: string, the postfix expression to be calculated
        :return: float, the calculated result
        """
        self.prepare(expression)
        stack = []
        
        for token in self.postfix_stack:
            if self.is_operator(token) and token not in '()':
                # Pop operands in reverse order
                second_value = stack.pop()
                first_value = stack.pop()
                result = self._calculate(first_value, second_value, token)
                stack.append(result)
            else:
                stack.append(token)
        
        return float(stack[0]) if stack else 0.0

    def prepare(self, expression):
        """
        Prepare the infix expression for conversion to postfix notation
        :param expression: string, the infix expression to be prepared
        """
        expression = self.transform(expression)
        self.postfix_stack = deque()
        op_stack = []
        
        # Tokenize the expression into numbers and operators
        tokens = re.findall(r'\d*\.\d+|\d+|[+\-*/%()]', expression)
        
        for token in tokens:
            if token.replace('.', '', 1).isdigit():
                self.postfix_stack.append(token)
            elif token == '(':
                op_stack.append(token)
            elif token == ')':
                while op_stack and op_stack[-1] != '(':
                    self.postfix_stack.append(op_stack.pop())
                if op_stack:
                    op_stack.pop()  # Remove '('
            elif self.is_operator(token):
                # Pop operators from stack if they have higher or equal precedence
                while op_stack and op_stack[-1] != '(' and self.compare(op_stack[-1], token):
                    self.postfix_stack.append(op_stack.pop())
                op_stack.append(token)
        
        while op_stack:
            self.postfix_stack.append(op_stack.pop())

    @staticmethod
    def is_operator(c):
        """
        Check if a character is an operator in {'+', '-', '*', '/', '(', ')', '%'}
        :param c: string, the character to be checked
        :return: bool, True if the character is an operator, False otherwise
        """
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        """
        Compare the precedence of two operators
        :param cur: string, the current operator (from stack)
        :param peek: string, the operator from the expression
        :return: bool, True if the current operator has higher or equal precedence, False otherwise
        """
        return self._PRIORITY.get(cur, 0) >= self._PRIORITY.get(peek, 0)

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        """
        Perform the mathematical calculation based on the given operands and operator
        :param first_value: string/float, the first operand
        :param second_value: string/float, the second operand
        :param current_op: string, the operator
        :return: float, the calculated result
        """
        v1, v2 = float(first_value), float(second_value)
        operation = ExpressionCalculator._OPERATIONS.get(current_op)
        if operation:
            return float(operation(v1, v2))
        return 0.0

    @staticmethod
    def transform(expression):
        """
        Transform the infix expression to a format suitable for conversion
        :param expression: string, the infix expression to be transformed
        :return: string, the transformed expression
        """
        return expression.replace(" ", "")
