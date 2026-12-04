```python
class Calculator:
    """
    A calculator for evaluating basic arithmetic expressions with operators +, -, *, /, ^.
    """

    def __init__(self):
        self._operators = {
            '+': (1, 'left', lambda x, y: x + y),
            '-': (1, 'left', lambda x, y: x - y),
            '*': (2, 'left', lambda x, y: x * y),
            '/': (2, 'left', lambda x, y: x / y),
            '^': (3, 'right', lambda x, y: x ** y)
        }

    def calculate(self, expression):
        """
        Calculate the value of a given expression.
        :param expression: string, arithmetic expression
        :return: float result or None if invalid
        >>> calculator = Calculator()
        >>> calculator.calculate('1+2-3')
        0.0
        """
        try:
            tokens = self._tokenize(expression)
            if tokens is None:
                return None
            return self._evaluate(tokens)
        except Exception:
            return None

    def _tokenize(self, expression):
        """Convert expression string into list of tokens (numbers and operators)."""
        tokens = []
        i = 0
        n = len(expression)
        
        while i < n:
            ch = expression[i]
            if ch.isspace():
                i += 1
                continue
            
            if ch.isdigit() or ch == '.':
                tokens.append(self._parse_number(expression, i))
                i = self._find_number_end(expression, i)
            elif ch in self._operators:
                # Handle unary minus
                if ch == '-' and (not tokens or tokens[-1] in self._operators):
                    # Unary minus: parse as negative number
                    i += 1
                    if i < n and (expression[i].isdigit() or expression[i] == '.'):
                        tokens.append(self._parse_number(expression, i, negative=True))
                        i = self._find_number_end(expression, i)
                    else:
                        return None  # Invalid unary minus
                else:
                    tokens.append(ch)
                    i += 1
            else:
                return None  # Invalid character
        return tokens

    def _parse_number(self, expression, start, negative=False):
        """Parse a number starting at index start."""
        end = self._find_number_end(expression, start)
        num_str = expression[start:end]
        if negative:
            num_str = '-' + num_str
        return float(num_str)

    def _find_number_end(self, expression, start):
        """Find the end index of a number starting at start."""
        i = start
        n = len(expression)
        while i < n and (expression[i].isdigit() or expression[i] == '.'):
            i += 1
        return i

    def _evaluate(self, tokens):
        """Evaluate token list using shunting-yard algorithm."""
        operand_stack = []
        operator_stack = []
        
        for token in tokens:
            if isinstance(token, float):
                operand_stack.append(token)
            else:  # operator
                self._process_operator(token, operand_stack, operator_stack)
        
        while operator_stack:
            self._apply_operator(operand_stack, operator_stack)
        
        return operand_stack[0] if len(operand_stack) == 1 else None

    def _process_operator(self, op, operand_stack, operator_stack):
        """Handle operator precedence and associativity."""
        curr_prec, curr_assoc, _ = self._operators[op]
        
        while operator_stack:
            top_op = operator_stack[-1]
            if top_op not in self._operators:
                break
            top_prec, top_assoc, _ = self._operators[top_op]
            
            if (curr_assoc == 'left' and top_prec >= curr_prec) or \
               (curr_assoc == 'right' and top_prec > curr_prec):
                self._apply_operator(operand_stack, operator_stack)
            else:
                break
        operator_stack.append(op)

    def _apply_operator(self, operand_stack, operator_stack):
        """Apply top operator to top two operands."""
        if len(operand_stack) < 2 or not operator_stack:
            return
        
        op = operator_stack.pop()
        right = operand_stack.pop()
        left = operand_stack.pop()
        _, _, func = self._operators[op]
        operand_stack.append(func(left, right))

    def precedence(self, operator):
        """
        Returns the priority of the specified operator.
        :param operator: string, given operator
        :return: int, the priority of the given operator, otherwise return 0
        >>> calculator = Calculator()
        >>> calculator.precedence('+')
        1
        >>> calculator.precedence('^')
        3
        """
        return self._operators.get(operator, (0,))[0]

    def apply_operator(self, operand_stack, operator_stack):
        """
        Apply the operator at the top of the operator stack to the top two operands.
        :param operand_stack: list
        :param operator_stack: list
        :return: updated operand_stack and operator_stack
        >>> calculator = Calculator()
        >>> calculator.apply_operator([1, 2, 3], ['+', '-'])
        ([1, -1], ['-'])
        """
        # Create copies to avoid modifying original lists in doctest
        op_stack = operand_stack[:]
        ot_stack = operator_stack[:]
        self._apply_operator(op_stack, ot_stack)
        return op_stack, ot_stack
```