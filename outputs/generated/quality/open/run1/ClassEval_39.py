from collections import deque
from decimal import Decimal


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

    def calculate(self, expression):
        """
        Calculate the result of the given postfix expression
        :param expression: string, the postfix expression to be calculated
        :return: float, the calculated result
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.calculate("2 + 3 * 4")
        14.0
        """
        transformed_expr = self.transform(expression)
        self.prepare(transformed_expr)
        
        stack = []
        while self.postfix_stack:
            token = self.postfix_stack.popleft()
            if self.is_operator(token) and token not in '()':
                # Postfix evaluation: pop two operands, apply operator, push result
                second_value = stack.pop()
                first_value = stack.pop()
                result = self._calculate(first_value, second_value, token)
                stack.append(result)
            else:
                stack.append(token)
        
        return float(stack[0])

    def prepare(self, expression):
        """
        Prepare the infix expression for conversion to postfix notation
        :param expression: string, the infix expression to be prepared
        >>> expression_calculator = ExpressionCalculator()
        >>> expression_calculator.prepare("2+3*4")

        expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']
        """
        output = []
        ops_stack = []
        i = 0
        while i < len(expression):
            char = expression[i]
            if char.isdigit() or char == '.':
                num = ""
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    num += expression[i]
                    i += 1
                output.append(num)
                continue
            elif char == '(':
                ops_stack.append(char)
            elif char == ')':
                while ops_stack and ops_stack[-1] != '(':
                    output.append(ops_stack.pop())
                if ops_stack:
                    ops_stack.pop()  # Remove '('
            elif self.is_operator(char):
                # Pop operators from stack while they have higher or equal precedence
                while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], char):
                    output.append(ops_stack.pop())
                ops_stack.append(char)
            i += 1
        
        while ops_stack:
            output.append(ops_stack.pop())
            
        self.postfix_stack = deque(output)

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
        priorities = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '(': 0, ')': -1}
        return priorities.get(cur, 0) >= priorities.get(peek, 0)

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
        # Convert to Decimal for precision as requested by docstring, then return as float for example consistency
        v1 = Decimal(str(first_value))
        v2 = Decimal(str(second_value))
        
        if current_op == '+':
            res = v1 + v2
        elif current_op == '-':
            res = v1 - v2
        elif current_op == '*':
            res = v1 * v2
        elif current_op == '/':
            res = v1 / v2
        elif current_op == '%':
            res = v1 % v2
        else:
            res = Decimal(0)
            
        return float(res)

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
        return expression.replace(" ", "")
