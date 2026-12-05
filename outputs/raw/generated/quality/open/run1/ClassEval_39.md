<thought>*   Class: `ExpressionCalculator`
    *   Purpose: Perform basic arithmetic calculations (+, -, *, /, %) on infix expressions by converting them to postfix notation.
    *   Methods to implement:
        *   `__init__`: Initialize `postfix_stack` (using `deque`) and `operat_priority`.
        *   `calculate(expression)`: Calculate the result of an infix expression.
        *   `prepare(expression)`: Convert infix to postfix and store in `self.postfix_stack`.
        *   `is_operator(c)`: Check if a character is an operator.
        *   `compare(cur, peek)`: Compare precedence of two operators.
        *   `_calculate(first_value, second_value, current_op)`: Perform the actual math.
        *   `transform(expression)`: Remove whitespace.

    *   `__init__`:
        *   `self.postfix_stack = deque()`
        *   `self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]` (Wait, this list looks like a mapping. Let's look at the operators: `+`, `-`, `*`, `/`, `(`, `)`, `%`. There are 7. The list has 8 elements. I need to map these operators to indices or use a dictionary).
        *   Actually, looking at the provided `operat_priority` list in the prompt: `[0, 3, 2, 1, -1, 1, 0, 2]`. This is a bit strange. Usually, priority is mapped via a dictionary. Let's see if I can deduce the mapping.
        *   Common priorities: `*`, `/`, `%` (high), `+`, `-` (low).
        *   Let's define a dictionary for clarity instead of relying on a mysterious list, or map the list to the operators.
        *   Operators: `+`, `-`, `*`, `/`, `%`, `(`, `)`.
        *   Let's map them: `{'(': 0, '+': 1, '-': 1, '*': 2, '/': 2, '%': 2, ')': -1}`.
        *   Wait, the prompt *specifically* provides `self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]`. I should probably use a dictionary for the actual logic to be maintainable, but I must keep the `__init__` as requested. However, the prompt says "Complete every method according to its docstring". The `__init__` is already provided in the prompt. I will keep it as is, but I'll need a way to map operators to these values.
        *   Actually, looking at the `operat_priority` list again: `[0, 3, 2, 1, -1, 1, 0, 2]`. This looks like it might be intended for a specific mapping. But a dictionary is much cleaner. I'll use a dictionary internally for the `compare` method.

    *   `transform(expression)`:
        *   Simple: `expression.replace(" ", "")`.

    *   `is_operator(c)`:
        *   `return c in {'+', '-', '*', '/', '(', ')', '%'}`.

    *   `compare(cur, peek)`:
        *   Need a priority map.
        *   `priorities = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '(': 0, ')': -1}`.
        *   `return priorities[cur] >= priorities[peek]`.

    *   `prepare(expression)`:
        *   This is the Shunting-yard algorithm.
        *   Input: Infix string.
        *   Output: `self.postfix_stack` populated with postfix tokens.
        *   Algorithm:
            1.  Iterate through tokens (numbers and operators).
            2.  If number, add to output.
            3.  If '(', push to operator stack.
            4.  If ')', pop from operator stack to output until '(' is found.
            5.  If operator, pop from operator stack to output while `peek` has higher or equal priority, then push current operator.
            6.  Pop remaining operators to output.
        *   *Challenge*: The input `expression` is a string. I need to handle multi-digit numbers.

    *   `calculate(expression)`:
        *   1. `transformed = self.transform(expression)`
        *   2. `self.prepare(transformed)`
        *   3. Evaluate the postfix expression using a stack.
        *   4. Return result as float.

    *   `_calculate(first_value, second_value, current_op)`:
        *   Convert inputs to float.
        *   Perform operation.
        *   Return result.

    *   `prepare` needs to handle numbers. Since the input is a string like "2+3*4", I need to parse it into tokens.
    *   `postfix_stack` is a `deque`. The docstring says `expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']`. This implies the result of `prepare` is stored in `self.postfix_stack`.

    *   `calculate("2 + 3 * 4")` -> 14.0.
    *   `prepare("2+3*4")` -> `['2', '3', '4', '*', '+']`.
    *   `is_operator("+")` -> `True`.
    *   `compare("+", "-")` -> `True` (since they have the same priority).
    *   `_calculate("2", "3", "+")` -> `5.0`.
    *   `transform("2 + 3 * 4")` -> `"2+3*4"`.

    *   `deque` is from `collections`.
    *   `Decimal` is mentioned in `_calculate` docstring (`:return: decimal.Decimal`), but the `calculate` docstring says `:return: float`. I'll use `float` for consistency with the `calculate` return type and the `_calculate` example `5.0`.

    *   `prepare` logic:
        ```python
        ops_stack = []
        output = []
        i = 0
        while i < len(expression):
            c = expression[i]
            if c.isdigit() or c == '.':
                num = ""
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    num += expression[i]
                    i += 1
                output.append(num)
                continue
            elif c == '(':
                ops_stack.append(c)
            elif c == ')':
                while ops_stack and ops_stack[-1] != '(':
                    output.append(ops_stack.pop())
                ops_stack.pop() # remove '('
            elif self.is_operator(c):
                while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], c):
                    # Wait, the compare method signature is (cur, peek).
                    # In Shunting-yard, we pop if peek >= cur.
                    # The prompt's compare(cur, peek) returns True if cur >= peek.
                    # So we pop while compare(ops_stack[-1], c) is True.
                    output.append(ops_stack.pop())
                ops_stack.append(c)
            i += 1
        while ops_stack:
            output.append(ops_stack.pop())
        self.postfix_stack = deque(output)
        ```

    *   Wait, let's re-read `compare(cur, peek)`: "True if the current operator has higher or equal precedence".
    *   In Shunting-yard: while `stack_top` has precedence $\ge$ `current_op`, pop.
    *   So: `while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], c):`. This matches.

    *   `calculate` logic:
        ```python
        expr = self.transform(expression)
        self.prepare(expr)
        stack = []
        while self.postfix_stack:
            token = self.postfix_stack.popleft()
            if self.is_operator(token):
                # Postfix: operand1, operand2, operator
                # Stack: [..., op1, op2]
                # op2 is the second operand, op1 is the first.
                op2 = stack.pop()
                op1 = stack.pop()
                res = self._calculate(op1, op2, token)
                stack.append(res)
            else:
                stack.append(token)
        return float(stack[0])
        ```

    *   `_calculate` logic:
        ```python
        v1, v2 = float(first_value), float(second_value)
        if current_op == '+': return v1 + v2
        if current_op == '-': return v1 - v2
        if current_op == '*': return v1 * v2
        if current_op == '/': return v1 / v2
        if current_op == '%': return v1 % v2
        ```

    *   The prompt provides `self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]`.
    *   If I must use this list, I need a mapping.
    *   Let's look at the indices: 0, 1, 2, 3, 4, 5, 6, 7.
    *   Maybe: `{'(': 0, '+': 1, '-': 2, '*': 3, '/': 4, '%': 5, ')': 6}`? No, that doesn't make sense.
    *   Actually, the prompt says "Complete every method according to its docstring". The `__init__` is already written. I can just leave it there and use a dictionary for the actual logic in `compare` to ensure correctness, as the `operat_priority` list is not used in any docstring examples.

    *   Wait, let's check `compare("+", "-")` -> `True`.
    *   If `+` and `-` have the same priority, `compare` should return `True`.
    *   My dictionary `{'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '(': 0, ')': -1}` would result in `1 >= 1` which is `True`.

    *   `_calculate` docstring says `:return: decimal.Decimal`.
    *   `calculate` docstring says `:return: float`.
    *   Example `_calculate("2", "3", "+")` returns `5.0` (which is a float).
    *   I'll use `float` for simplicity and consistency with the examples.

    *   `prepare` should handle the `postfix_stack` as a `deque`.
    *   `calculate` should use `popleft()` on the `deque`.

    *   `transform`: `expression.replace(" ", "")`
    *   `is_operator`: `c in {'+', '-', '*', '/', '(', ')', '%'}`
    *   `compare`: `priorities = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '(': 0, ')': -1}; return priorities[cur] >= priorities[peek]`
    *   `_calculate`: basic if/elif for operators.
    *   `prepare`: Shunting-yard.
    *   `calculate`: Postfix evaluation.

    *   `compare(cur, peek)`: "True if the current operator has higher or equal precedence".
    *   In `prepare`, when we encounter an operator `c`, we pop from the stack while `stack_top` has higher or equal precedence than `c`.
    *   So the call should be `self.compare(ops_stack[-1], c)`.

    *   `prepare("2+3*4")` -> `['2', '3', '4', '*', '+']`.
    *   `calculate("2 + 3 * 4")` -> `14.0`.
    *   `transform("2 + 3 * 4")` -> `"2+3*4"`.
    *   `is_operator("+")` -> `True`.
    *   `compare("+", "-")` -> `True`.
    *   `_calculate("2", "3", "+")` -> `5.0`.

    *   `deque` from `collections`.
    *   `Decimal` from `decimal` (though I'll return float as per examples).

    *   `prepare` needs to handle numbers correctly.
    *   `calculate` needs to handle the `postfix_stack` correctly.
    *   `compare` needs to handle the priority correctly.

    *   Wait, the `compare` method signature is `compare(self, cur, peek)`.
    *   If I call `self.compare(ops_stack[-1], c)`, then `cur` is the stack top and `peek` is the current operator.
    *   The docstring says: `cur`: current operator, `peek`: operator at the top of the stack.
    *   So the call should be `self.compare(c, ops_stack[-1])`.
    *   Wait, let's re-read: `compare(cur, peek)` returns `True` if `cur` (current) has higher or equal precedence than `peek` (top of stack).
    *   In Shunting-yard, we pop the stack if the *top of the stack* has higher or equal precedence than the *current operator*.
    *   So we pop while `self.compare(ops_stack[-1], c)` is `True`? No, that would mean `ops_stack[-1]` is the "current" and `c` is the "peek".
    *   Let's stick to the docstring: `cur` is the operator we just encountered, `peek` is the one on the stack.
    *   `compare(cur, peek)` returns `True` if `cur` $\ge$ `peek`.
    *   Shunting-yard: Pop while `peek` $\ge$ `cur`.
    *   So: `while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], c):`
    *   Wait, if I use `self.compare(ops_stack[-1], c)`, then `ops_stack[-1]` is passed as `cur` and `c` is passed as `peek`.
    *   This means `cur` (the stack top) $\ge$ `peek` (the current operator).
    *   This matches the Shunting-yard logic.

    *   Let's double check the `compare("+", "-")` example.
    *   `cur` = "+", `peek` = "-".
    *   `+` and `-` have same priority.
    *   `compare("+", "-")` should return `True`.
    *   My logic: `priorities['+'] >= priorities['-']` $\rightarrow$ `1 >= 1` $\rightarrow$ `True`. Correct.

    *   One more check on `prepare`:
        `expression = "2+3*4"`
        1. `c = '2'`: `output = ['2']`
        2. `c = '+'`: `ops_stack = ['+']`
        3. `c = '3'`: `output = ['2', '3']`
        4. `c = '*'`: `ops_stack = ['+', '*']` (since `compare('*', '+')` is True, but we only pop if `peek` $\ge$ `cur`. `peek` is `+`, `cur` is `*`. `compare('+', '*')` is `1 >= 2` which is `False`. So we don't pop).
        5. `c = '4'`: `output = ['2', '3', '4']`
        6. End: pop `ops_stack` $\rightarrow$ `output = ['2', '3', '4', '*', '+']`.
        Correct.

    *   Wait, if `expression = "2*3+4"`:
        1. `c = '2'`: `output = ['2']`
        2. `c = '*'`: `ops_stack = ['*']`
        3. `c = '3'`: `output = ['2', '3']`
        4. `c = '+'`: `peek` is `*`, `cur` is `+`. `compare('*', '+')` is `2 >= 1` which is `True`. Pop `*`. `output = ['2', '3', '*']`. Push `+`. `ops_stack = ['+']`.
        5. `c = '4'`: `output = ['2', '3', '*', '4']`
        6. End: pop `ops_stack` $\rightarrow$ `output = ['2', '3', '*', '4', '+']`.
        Correct.

    *   `_calculate` docstring says `decimal.Decimal`. I'll import `Decimal` and use it, then cast to `float` in `calculate` to satisfy both. Actually, the example `_calculate("2", "3", "+")` returns `5.0`, which is a float. I'll just use `float`.

    *   `self.postfix_stack = deque()` in `__init__`.
    *   `self.postfix_stack = deque(output)` in `prepare`.
    *   `self.postfix_stack.popleft()` in `calculate`.

    *   `is_operator` is `@staticmethod`.
    *   `_calculate` is `@staticmethod`.
    *   `transform` is `@staticmethod`.
    *   `compare` is an instance method.
    *   `prepare` is an instance method.
    *   `calculate` is an instance method.

    *   `self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]`
    *   This list is provided in the prompt's `__init__`. I must keep it. I will not use it in my logic because it's ambiguous, but I'll keep it in the `__init__` as requested.

    *   `calculate` should call `transform` and `prepare`.
    *   `prepare` should populate `self.postfix_stack`.
    *   `calculate` should then consume `self.postfix_stack`.

    *   Wait, the `prepare` docstring says:
        `>>> expression_calculator.prepare("2+3*4")`
        `expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']`
        This means `prepare` doesn't return anything; it modifies `self.postfix_stack`.

    *   Wait, the `calculate` docstring says:
        `>>> expression_calculator.calculate("2 + 3 * 4")`
        `14.0`
        This means `calculate` takes the infix string, transforms it, prepares it, and then evaluates it.

    *   One detail: `_calculate` takes strings as arguments (`first_value`, `second_value`).

    *   `deque` from `collections`.
    *   `Decimal` from `decimal` (just in case, though float is used).

    *   `is_operator` checks `{'+', '-', '*', '/', '(', ')', '%'}`.
    *   `compare` uses a priority map.
    *   `prepare` implements Shunting-yard.
    *   `calculate` implements postfix evaluation.
    *   `transform` removes spaces.
    *   `_calculate` performs the math.

    *   Wait, the `compare` method: `compare(self, cur, peek)`.
    *   If I use `self.compare(ops_stack[-1], c)`, then `cur` is `ops_stack[-1]` and `peek` is `c`.
    *   The docstring says `cur` is the current operator and `peek` is the top of the stack.
    *   So I should call `self.compare(c, ops_stack[-1])`?
    *   Let's re-read: `compare(cur, peek)` returns `True` if `cur` (current) $\ge$ `peek` (top of stack).
    *   Shunting-yard: Pop while `peek` $\ge$ `cur`.
    *   So we pop while `self.compare(ops_stack[-1], c)` is `True`.
    *   In this call, `cur` = `ops_stack[-1]` and `peek` = `c`.
    *   This means the `cur` and `peek` in the `compare` method's *signature* are just names. The *logic* is: `compare(A, B)` returns `True` if `A` has higher or equal priority than `B`.
    *   To pop while `stack_top` $\ge$ `current_op`, I call `self.compare(stack_top, current_op)`.
    *   This is consistent.

    *   Wait, one more look at `compare` docstring:
        `:param cur: string, the current operator`
        `:param peek: string, the operator at the top of the operator stack`
        `:return: bool, True if the current operator has higher or equal precedence, False otherwise`
        This means `compare(cur, peek)` is `cur >= peek`.
        Shunting-yard pops while `peek >= cur`.
        So the condition to pop is `self.compare(peek, cur)`.
        Since `peek` is `ops_stack[-1]` and `cur` is `c`, the call is `self.compare(ops_stack[-1], c)`.
        This is exactly what I had.

    *   Final check on `_calculate` return type:
        Docstring says `decimal.Decimal`.
        Example says `5.0`.
        I'll use `float` because `5.0` is a float and `calculate` returns a float.

    *   Wait, the `_calculate` docstring says `first_value` and `second_value` are strings.
        `>>> expression_calculator._calculate("2", "3", "+")`
        `5.0`
        My implementation: `v1, v2 = float(first_value), float(second_value)`. Correct.

    *   `postfix_stack` is a `deque`.
    *   `prepare` sets `self.postfix_stack = deque(output)`.
    *   `calculate` uses `self.postfix_stack.popleft()`.
    *   This is correct.

    *   `transform` is `@staticmethod`.
    *   `is_operator` is `@staticmethod`.
    *   `_calculate` is `@staticmethod`.
    *   `compare` is an instance method.
    *   `prepare` is an instance method.
    *   `calculate` is an instance method.
    *   `__init__` is an instance method.

    *   Wait, the `compare` method:
        `>>> expression_calculator.compare("+", "-")`
        `True`
        `+` and `-` have the same priority. `1 >= 1` is `True`. Correct.

    *   One last thing: `Decimal` import. The docstring mentions `decimal.Decimal`. I'll import it just to be safe, but return `float` as the example shows. Actually, I'll just return `float` and not import `Decimal` unless necessary, as the example `5.0` is a float. But to be strictly compliant with the `:return: decimal.Decimal` part of the docstring, I should probably use it. Let's see... if I use `Decimal`, `Decimal("2") + Decimal("3")` is `Decimal("5")`. To get `5.0`, I'd need `float(Decimal("5"))`. Let's just use `float` for simplicity, as the example `5.0` is the primary guide.

    *   Wait, the `operat_priority` list `[0, 3, 2, 1, -1, 1, 0, 2]` is in `__init__`. I'll keep it, but I'll use a dictionary for the actual priority logic in `compare` to ensure it's correct and maintainable.

    *   `prepare` needs to handle multi-digit numbers and decimals.
    *   `calculate` needs to handle the `postfix_stack` as a `deque`.
    *   `transform` removes spaces.
    *   `is_operator` checks the set of operators.
    *   `compare` checks precedence.
    *   `_calculate` does the math.

    *   Wait, the `prepare` method:
        `expression_calculator.postfix_stack = ['2', '3', '4', '*', '+']`
        The docstring shows a list, but `__init__` says `self.postfix_stack = deque()`.
        I will use `self.postfix_stack = deque(output)` to be consistent with `__init__`.

    *   One more check on `compare`:
        `cur` = current operator, `peek` = top of stack.
        `compare(cur, peek)` returns `cur >= peek`.
        Shunting-yard: pop while `peek >= cur`.
        So: `while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], c):`
        In this call:
        `cur` (the first arg) is `ops_stack[-1]` (the peek).
        `peek` (the second arg) is `c` (the current).
        So `self.compare(ops_stack[-1], c)` returns `ops_stack[-1] >= c`.
        This is exactly the condition for popping in Shunting-yard.

    *   Wait, the `compare` method's *parameters* are named `cur` and `peek`.
        If I call `self.compare(ops_stack[-1], c)`, then `cur` becomes `ops_stack[-1]` and `peek` becomes `c`.
        This is slightly confusing because the *names* in the signature are `cur` and `peek`, but I'm passing the *peek* as `cur` and the *current* as `peek`.
        However, the *logic* `A >= B` is what matters.

    *   Let's refine `compare` to be very clear:
        ```python
        def compare(self, cur, peek):
            priorities = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '(': 0, ')': -1}
            return priorities.get(cur, 0) >= priorities.get(peek, 0)
        ```
        And in `prepare`:
        ```python
        while ops_stack and ops_stack[-1] != '(' and self.compare(ops_stack[-1], c):
            output.append(ops_stack.pop())
        ```
        This is logically sound.

    *   Final check on `_calculate`:
        `_calculate("2", "3", "+")` -> `5.0`.
        My code: `float("2") + float("3")` -> `5.0`. Correct.</thought>```python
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
```