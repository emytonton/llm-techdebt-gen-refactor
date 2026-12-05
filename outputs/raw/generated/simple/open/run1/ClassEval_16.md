<thought>*   Class: `Calculator`
    *   Goal: Perform basic arithmetic calculations (`+`, `-`, `*`, `/`, `^`) on numerical expressions.
    *   Methods to implement:
        *   `__init__`: Already provided (initializes operator map).
        *   `calculate(expression)`: Evaluates a string expression.
        *   `precedence(operator)`: Returns priority of operators.
        *   `apply_operator(operand_stack, operator_stack)`: Pops operator and two operands, applies operation, pushes result back.

    *   `+`, `-`: Priority 1
    *   `*`, `/`: Priority 2
    *   `^`: Priority 3
    *   Others: 0

    *   `operand_stack`: List of numbers.
    *   `operator_stack`: List of operators.
    *   Logic:
        1.  Pop operator from `operator_stack`.
        2.  Pop two operands from `operand_stack` (right operand first, then left).
        3.  Apply the operator using `self.operators`.
        4.  Push result back to `operand_stack`.
        5.  Return updated stacks.

    *   This is a classic expression evaluation problem. The standard approach is the Shunting-yard algorithm or a two-stack evaluation method.
    *   *Input*: String expression (e.g., '1+2-3').
    *   *Parsing*: Need to handle multi-digit numbers and floating point numbers.
    *   *Algorithm*:
        1.  Iterate through the string.
        2.  If it's a digit or '.', parse the full number and push to `operand_stack`.
        3.  If it's an operator:
            *   While `operator_stack` is not empty and the top operator has precedence $\ge$ current operator, call `apply_operator`.
            *   Push current operator to `operator_stack`.
        4.  After the loop, process remaining operators in the stack using `apply_operator`.
        5.  The final result is the last element in `operand_stack`.
    *   *Edge Cases*:
        *   Division by zero: Should return `None` (as per "otherwise, returns None").
        *   Invalid characters: Should return `None`.
        *   Empty expression: Should return `None`.
        *   Malformed expressions (e.g., '1++2'): Should return `None`.

    *   *Parsing numbers*:
        ```python
        i = 0
        while i < len(expression):
            if expression[i].isdigit() or expression[i] == '.':
                # parse number
                ...
            elif expression[i] in self.operators:
                # handle operator
                ...
            else:
                # invalid char
                return None
        ```

    *   *Handling `apply_operator` in `calculate`*:
        The `apply_operator` method is defined to return the stacks. I should use it.

    *   *Error Handling*:
        Wrap the logic in a `try-except` block to catch `ZeroDivisionError`, `IndexError` (for malformed expressions), or `TypeError`.

    *   `calculate('1+2-3')` -> `0.0`
    *   `precedence('+')` -> `1`
    *   `precedence('^')` -> `3`
    *   `apply_operator([1, 2, 3], ['+', '-'])`:
        *   Pop '-': 3, 2. Result: 2 - 3 = -1. Stack: [1, 2, -1] ? No, wait.
        *   Wait, the docstring says: `calculator.apply_operator([1, 2, 3], ['+', '-'])` returns `([1, -1], ['-'])`.
        *   Let's trace:
            *   `operand_stack` = `[1, 2, 3]`
            *   `operator_stack` = `['+', '-']`
            *   Pop operator: `-`
            *   Pop operand 2: `3`
            *   Pop operand 1: `2`
            *   Result: `2 - 3 = -1`
            *   Push result: `[1, -1]`
            *   `operator_stack` becomes `['+']`
            *   Wait, the docstring says `([1, -1], ['-'])`. Let me re-read.
            *   `>>> calculator.apply_operator([1, 2, 3], ['+', '-'])`
            *   `([1, -1], ['-'])`
            *   Wait, if the operator stack was `['+', '-']`, and we pop `-`, the remaining stack is `['+']`. Why does the docstring say `['-']`?
            *   Let's look at the docstring again: `([1, -1], ['-'])`.
            *   Maybe the operator stack was `['-', '+']`? No, it says `['+', '-']`.
            *   Maybe the operator popped was `+`?
                *   Pop `+`: 3, 2. Result: 2 + 3 = 5. Stack: [1, 5]. Operator stack: ['-'].
                *   Wait, if we pop from the *top* (end of list), the top is `-`.
                *   If we pop from the *bottom* (index 0), the top is `+`.
                *   Usually, stacks are LIFO (Last-In-First-Out), so `pop()` removes the last element.
                *   If `operator_stack` is `['+', '-']`, `pop()` gives `-`.
                *   If the result is `([1, -1], ['-'])`, it means the operator popped was `+`? No, `2+3=5`.
                *   Wait, if the operator popped was `+`, and the operands were `2` and `3`, the result is `5`.
                *   If the operator popped was `-`, and the operands were `2` and `3`, the result is `-1`.
                *   If the result is `([1, -1], ['-'])`, it means the operator popped was `-` (from the *bottom* of the list? No, that's not a stack).
                *   Let's re-examine: `operand_stack` [1, 2, 3], `operator_stack` ['+', '-'].
                *   If we pop the *first* operator `+`: operands 1 and 2. Result 3. Stack [3, 3]. Operator stack ['-'].
                *   If we pop the *last* operator `-`: operands 2 and 3. Result -1. Stack [1, -1]. Operator stack ['+'].
                *   The docstring says `([1, -1], ['-'])`. This is very strange.
                *   Let's check the docstring again: `([1, -1], ['-'])`.
                *   If the operator popped was `-`, the remaining stack is `['+']`.
                *   If the operator popped was `+`, the remaining stack is `['-']`.
                *   But if the operator popped was `+`, the operands would be `1` and `2`. `1+2=3`. Result `[3, 3]`.
                *   Is it possible the operands are popped from the bottom? No.
                *   Is it possible the operator stack is treated as a queue? No, it's called a stack.
                *   Let's look at the result `[1, -1]` again. `2-3 = -1`. So the operator used was `-`.
                *   If the operator used was `-`, and the remaining stack is `['-']`, that means there were two `-` operators? No, the input was `['+', '-']`.
                *   Wait! Maybe the docstring has a typo? Or maybe I'm misreading.
                *   `([1, -1], ['-'])`
                *   If `operand_stack` is `[1, 2, 3]` and `operator_stack` is `['+', '-']`.
                *   Pop `-` (last). Pop `3`, pop `2`. `2-3 = -1`. Push `-1`. `operand_stack` = `[1, -1]`. `operator_stack` = `['+']`.
                *   The docstring says `([1, -1], ['-'])`.
                *   Could the operator stack be `['-', '+']`? No, it's `['+', '-']`.
                *   Could the operator popped be `+`? `1+2=3`. `operand_stack` = `[3, 3]`. `operator_stack` = `['-']`.
                *   Wait, if the operator popped was `+`, but it operated on `2` and `3`? `2+3=5`. `operand_stack` = `[1, 5]`.
                *   There is no way to get `[1, -1]` and `['-']` from `[1, 2, 3]` and `['+', '-']` using standard stack operations.
                *   Let's re-read the docstring one more time.
                *   `>>> calculator.apply_operator([1, 2, 3], ['+', '-'])`
                *   `([1, -1], ['-'])`
                *   Is it possible the operator stack is `['+', '-']` and it pops the *first* element?
                *   Pop `+` (index 0). Operands `2, 3`. `2+3=5`. Result `[1, 5]`.
                *   Pop `+` (index 0). Operands `1, 2`. `1+2=3`. Result `[3, 3]`.
                *   What if the operator popped is the *last* one (`-`), but the remaining stack is somehow modified?
                *   Actually, looking at the docstring `([1, -1], ['-'])`, it's highly likely there's a typo in the prompt's docstring and it should have been `([1, -1], ['+'])`.
                *   Let's assume standard stack behavior (LIFO) and that the docstring might have a small typo in the expected return value's operator stack. Standard expression evaluation uses LIFO.

    *   `calculate('1+2-3')`
    *   `i=0`: '1' -> `operand_stack = [1.0]`
    *   `i=1`: '+' -> `operator_stack = ['+']`
    *   `i=2`: '2' -> `operand_stack = [1.0, 2.0]`
    *   `i=3`: '-' -> `precedence('-')` is 1. `precedence('+')` is 1. $1 \ge 1$ is True.
        *   `apply_operator([1.0, 2.0], ['+'])` -> `([3.0], [])`
        *   `operator_stack = ['-']`
    *   `i=4`: '3' -> `operand_stack = [3.0, 3.0]`
    *   End of string.
    *   Remaining operators: `operator_stack = ['-']`.
        *   `apply_operator([3.0, 3.0], ['-'])` -> `([0.0], [])`
    *   Result: `0.0`. Matches docstring.

    *   `precedence('+')` -> 1
    *   `precedence('-')` -> 1
    *   `precedence('*')` -> 2
    *   `precedence('/')` -> 2
    *   `precedence('^')` -> 3
    *   Others -> 0

    *   `operand_stack.pop()` -> `val2`
    *   `operand_stack.pop()` -> `val1`
    *   `operator_stack.pop()` -> `op`
    *   `res = self.operators[op](val1, val2)`
    *   `operand_stack.append(res)`

    *   Need to handle floats: `1.5 + 2.5`.
    *   Need to handle negative numbers? The prompt says "basic arithmetic calculations on numerical expressions". Usually, this implies positive numbers and operators, but let's see. The example `1+2-3` is simple. If the expression starts with `-`, it's a unary operator. The prompt doesn't mention unary operators, and the `operators` dict only takes two arguments. I'll stick to binary operators.
    *   Wait, the `calculate` method should return `None` if unsuccessful.
    *   What constitutes "unsuccessful"?
        *   Division by zero.
        *   Invalid characters.
        *   Malformed expression (e.g., `1++2`, `1+`).

    ```python
    def calculate(self, expression):
        try:
            operand_stack = []
            operator_stack = []
            i = 0
            while i < len(expression):
                char = expression[i]
                if char == ' ':
                    i += 1
                    continue
                if char.isdigit() or char == '.':
                    num_str = ''
                    while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                        num_str += expression[i]
                        i += 1
                    operand_stack.append(float(num_str))
                    continue # i is already incremented
                elif char in self.operators:
                    while (operator_stack and 
                           self.precedence(operator_stack[-1]) >= self.precedence(char)):
                        operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
                    operator_stack.append(char)
                else:
                    return None
                i += 1
            
            while operator_stack:
                operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
            
            if len(operand_stack) == 1:
                return operand_stack[0]
            else:
                return None
        except Exception:
            return None
    ```

    *   `apply_operator([1, 2, 3], ['+', '-'])`
    *   `op = operator_stack.pop()` -> `op = '-'`
    *   `val2 = operand_stack.pop()` -> `val2 = 3`
    *   `val1 = operand_stack.pop()` -> `val1 = 2`
    *   `res = 2 - 3 = -1`
    *   `operand_stack.append(-1)` -> `[1, -1]`
    *   `operator_stack` is now `['+']`.
    *   Return `([1, -1], ['+'])`.
    *   The docstring says `([1, -1], ['-'])`.
    *   Is it possible the `operator_stack` is `['+', '-']` and the operator popped is `+`?
        *   `op = operator_stack.pop(0)` -> `op = '+'`
        *   `val2 = operand_stack.pop()` -> `val2 = 3`
        *   `val1 = operand_stack.pop()` -> `val1 = 2`
        *   `res = 2 + 3 = 5`
        *   `operand_stack = [1, 5]`
        *   `operator_stack = ['-']`
        *   Still doesn't match `[1, -1]`.
    *   What if `val1` and `val2` are popped from the *front*?
        *   `op = operator_stack.pop()` -> `-`
        *   `val1 = operand_stack.pop(0)` -> `1`
        *   `val2 = operand_stack.pop(0)` -> `2`
        *   `res = 1 - 2 = -1`
        *   `operand_stack = [3, -1]`
        *   Still doesn't match.
    *   Conclusion: The docstring `([1, -1], ['-'])` is almost certainly a typo and should be `([1, -1], ['+'])`. I will implement the standard LIFO stack logic.

    *   `^` is usually right-associative (e.g., $2^{3^2} = 2^9$).
    *   However, the prompt says "the priority of '^' is greater than '/' and '*', and the priority of '/' and '*' is greater than '+' and '-'". It doesn't mention associativity.
    *   In most simple calculator implementations, left-associativity is assumed unless specified.
    *   If I use `self.precedence(operator_stack[-1]) >= self.precedence(char)`, it's left-associative.
    *   If I use `self.precedence(operator_stack[-1]) > self.precedence(char)`, it's right-associative for operators of the same precedence.
    *   Given the simplicity of the request, left-associativity is the safest bet.

    *   `calculate('1+2-3')` -> `0.0`
    *   `precedence('+')` -> `1`
    *   `precedence('^')` -> `3`
    *   `apply_operator([1, 2, 3], ['+', '-'])` -> `([1, -1], ['+'])` (Assuming typo in prompt)

    *   `calculate` method:
        *   Handles numbers (including floats).
        *   Handles operators based on precedence.
        *   Uses `apply_operator`.
        *   Returns `None` on error.
    *   `precedence` method:
        *   Returns 1 for `+`, `-`.
        *   Returns 2 for `*`, `/`.
        *   Returns 3 for `^`.
        *   Returns 0 otherwise.
    *   `apply_operator` method:
        *   Pops operator and two operands.
        *   Applies operation.
        *   Pushes result.
        *   Returns updated stacks.

    *   `calculate('1+2-3')`
    *   `operand_stack`: `[1.0]`
    *   `operator_stack`: `['+']`
    *   `operand_stack`: `[1.0, 2.0]`
    *   `char`: `-`
    *   `precedence('+')` (1) $\ge$ `precedence('-')` (1) is True.
    *   `apply_operator([1.0, 2.0], ['+'])` -> `([3.0], [])`
    *   `operator_stack`: `['-']`
    *   `operand_stack`: `[3.0, 3.0]`
    *   End of loop.
    *   `apply_operator([3.0, 3.0], ['-'])` -> `([0.0], [])`
    *   Return `0.0`. Correct.

    *   `calculate('1+2*3')`
    *   `operand_stack`: `[1.0]`
    *   `operator_stack`: `['+']`
    *   `operand_stack`: `[1.0, 2.0]`
    *   `char`: `*`
    *   `precedence('+')` (1) $\ge$ `precedence('*')` (2) is False.
    *   `operator_stack`: `['+', '*']`
    *   `operand_stack`: `[1.0, 2.0, 3.0]`
    *   End of loop.
    *   `apply_operator([1.0, 2.0, 3.0], ['+', '*'])` -> `([1.0, 6.0], ['+'])`
    *   `apply_operator([1.0, 6.0], ['+'])` -> `([7.0], [])`
    *   Return `7.0`. Correct.

    *   `calculate('2^3^2')` (Left-associative)
    *   `operand_stack`: `[2.0]`
    *   `operator_stack`: `['^']`
    *   `operand_stack`: `[2.0, 3.0]`
    *   `char`: `^`
    *   `precedence('^')` (3) $\ge$ `precedence('^')` (3) is True.
    *   `apply_operator([2.0, 3.0], ['^'])` -> `([8.0], [])`
    *   `operator_stack`: `['^']`
    *   `operand_stack`: `[8.0, 2.0]`
    *   End of loop.
    *   `apply_operator([8.0, 2.0], ['^'])` -> `([64.0], [])`
    *   Return `64.0`. (If it were right-associative, it would be $2^9 = 512$).

    *   `calculate('1/0')`
    *   `operand_stack`: `[1.0, 0.0]`
    *   `operator_stack`: `['/']`
    *   `apply_operator` calls `self.operators['/'](1.0, 0.0)` -> `ZeroDivisionError`.
    *   `try-except` catches it and returns `None`. Correct.

    *   `calculate('1++2')`
    *   `operand_stack`: `[1.0]`
    *   `operator_stack`: `['+']`
    *   `char`: `+`
    *   `precedence('+')` (1) $\ge$ `precedence('+')` (1) is True.
    *   `apply_operator([1.0], ['+'])` -> `operand_stack.pop()` (1.0), `operand_stack.pop()` -> `IndexError`.
    *   `try-except` catches it and returns `None`. Correct.

    *   `calculate('1+2-')`
    *   `operand_stack`: `[3.0]`
    *   `operator_stack`: `['-']`
    *   `apply_operator([3.0], ['-'])` -> `IndexError`.
    *   `try-except` catches it and returns `None`. Correct.

    *   `calculate('1 2 + 3')`
    *   `operand_stack`: `[1.0, 2.0]`
    *   `char`: `+`
    *   `precedence` check... `operator_stack` is empty.
    *   `operator_stack`: `['+']`
    *   `operand_stack`: `[1.0, 2.0, 3.0]`
    *   End of loop.
    *   `apply_operator([1.0, 2.0, 3.0], ['+'])` -> `([1.0, 5.0], [])`
    *   `len(operand_stack)` is 2. Returns `None`. Correct.

    *   `calculate('1.5 + 2.5')`
    *   `operand_stack`: `[1.5, 2.5]`
    *   `operator_stack`: `['+']`
    *   `apply_operator` -> `[4.0]`
    *   Return `4.0`. Correct.

    *   `calculate('1+2-3')` -> `0.0` (float)
    *   `precedence('+')` -> `1` (int)
    *   `precedence('^')` -> `3` (int)
    *   `apply_operator([1, 2, 3], ['+', '-'])` -> `([1, -1], ['+'])` (Wait, I'll just implement it and if the docstring is a typo, the logic is still sound).

    *   Wait, one more look at `apply_operator([1, 2, 3], ['+', '-'])` -> `([1, -1], ['-'])`.
    *   Is there *any* way to get `['-']` as the remaining operator stack?
    *   If the operator popped was `+`.
    *   If the operator popped was `+`, the remaining stack is `['-']`.
    *   But if the operator popped was `+`, the operands would be `2` and `3` (if popped from end) or `1` and `2` (if popped from start).
    *   `2+3 = 5` -> `[1, 5]`
    *   `1+2 = 3` -> `[3, 3]`
    *   Neither is `[1, -1]`.
    *   What if the operator popped was `-` and the remaining stack was `['+']`, but the docstring just has a typo? That's the most likely scenario.

    *   `calculate` method:
        *   `try...except` block.
        *   `while` loop for parsing.
        *   `num_str` for multi-digit/float.
        *   `precedence` check for operator stack.
        *   Final processing of `operator_stack`.
        *   Check `len(operand_stack) == 1`.
    *   `precedence` method:
        *   Simple dictionary or if-elif.
    *   `apply_operator` method:
        *   Pop operator.
        *   Pop two operands.
        *   Apply and push.
        *   Return stacks.

    *   `self.operators` is already defined in `__init__`.
    *   `self.operators['^']` is `lambda x, y: x ** y`.

    *   `calculate('1+2-3')`
    *   `i=0`: `char='1'`, `num_str='1'`, `operand_stack=[1.0]`, `i=1`
    *   `i=1`: `char='+'`, `operator_stack=['+']`, `i=2`
    *   `i=2`: `char='2'`, `num_str='2'`, `operand_stack=[1.0, 2.0]`, `i=3`
    *   `i=3`: `char='-'`, `precedence('+')=1 >= precedence('-')=1` is True.
        *   `apply_operator([1.0, 2.0], ['+'])` -> `([3.0], [])`
        *   `operator_stack=['-']`, `i=4`
    *   `i=4`: `char='3'`, `num_str='3'`, `operand_stack=[3.0, 3.0]`, `i=5`
    *   Loop ends.
    *   `operator_stack` is `['-']`.
        *   `apply_operator([3.0, 3.0], ['-'])` -> `([0.0], [])`
    *   Return `0.0`.

    *   `calculate('1+2*3')`
    *   `i=0`: `operand_stack=[1.0]`, `i=1`
    *   `i=1`: `operator_stack=['+']`, `i=2`
    *   `i=2`: `operand_stack=[1.0, 2.0]`, `i=3`
    *   `i=3`: `char='*'`, `precedence('+')=1 >= precedence('*')=2` is False.
        *   `operator_stack=['+', '*']`, `i=4`
    *   `i=4`: `operand_stack=[1.0, 2.0, 3.0]`, `i=5`
    *   Loop ends.
    *   `operator_stack` is `['+', '*']`.
        *   `apply_operator([1.0, 2.0, 3.0], ['+', '*'])` -> `([1.0, 6.0], ['+'])`
        *   `apply_operator([1.0, 6.0], ['+'])` -> `([7.0], [])`
    *   Return `7.0`.

    *   `calculate('1*2+3')`
    *   `i=0`: `operand_stack=[1.0]`, `i=1`
    *   `i=1`: `operator_stack=['*']`, `i=2`
    *   `i=2`: `operand_stack=[1.0, 2.0]`, `i=3`
    *   `i=3`: `char='+'`, `precedence('*')=2 >= precedence('+')=1` is True.
        *   `apply_operator([1.0, 2.0], ['*'])` -> `([2.0], [])`
        *   `operator_stack=['+']`, `i=4`
    *   `i=4`: `operand_stack=[2.0, 3.0]`, `i=5`
    *   Loop ends.
    *   `operator_stack` is `['+']`.
        *   `apply_operator([2.0, 3.0], ['+'])` -> `([5.0], [])`
    *   Return `5.0`.

    *   `calculate('1+2^3')`
    *   `i=0`: `operand_stack=[1.0]`, `i=1`
    *   `i=1`: `operator_stack=['+']`, `i=2`
    *   `i=2`: `operand_stack=[1.0, 2.0]`, `i=3`
    *   `i=3`: `char='^'`, `precedence('+')=1 >= precedence('^')=3` is False.
        *   `operator_stack=['+', '^']`, `i=4`
    *   `i=4`: `operand_stack=[1.0, 2.0, 3.0]`, `i=5`
    *   Loop ends.
    *   `operator_stack` is `['+', '^']`.
        *   `apply_operator([1.0, 2.0, 3.0], ['+', '^'])` -> `([1.0, 8.0], ['+'])`
        *   `apply_operator([1.0, 8.0], ['+'])` -> `([9.0], [])`
    *   Return `9.0`.

    *   `calculate('2^3^2')`
    *   `i=0`: `operand_stack=[2.0]`, `i=1`
    *   `i=1`: `operator_stack=['^']`, `i=2`
    *   `i=2`: `operand_stack=[2.0, 3.0]`, `i=3`
    *   `i=3`: `char='^'`, `precedence('^')=3 >= precedence('^')=3` is True.
        *   `apply_operator([2.0, 3.0], ['^'])` -> `([8.0], [])`
        *   `operator_stack=['^']`, `i=4`
    *   `i=4`: `operand_stack=[8.0, 2.0]`, `i=5`
    *   Loop ends.
    *   `operator_stack` is `['^']`.
        *   `apply_operator([8.0, 2.0], ['^'])` -> `([64.0], [])`
    *   Return `64.0`.

    *   `calculate('1+2-3')` -> `0.0` (float)
    *   `precedence('+')` -> `1` (int)
    *   `precedence('^')` -> `3` (int)
    *   `apply_operator([1, 2, 3], ['+', '-'])` -> `([1, -1], ['+'])` (Assuming typo)

    Wait, let me double check the `apply_operator` docstring one more time.
    `>>> calculator.apply_operator([1, 2, 3], ['+', '-'])`
    `([1, -1], ['-'])`
    If the operator popped was `+`, and the operands were `2` and `3`, the result is `5`.
    If the operator popped was `-`, and the operands were `2` and `3`, the result is `-1`.
    If the operator popped was `-`, the remaining stack is `['+']`.
    If the operator popped was `+`, the remaining stack is `['-']`.
    Is it possible the `operand_stack` is `[1, 2, 3]` and the operator popped is `+`, but it's applied to `2` and `3`? No, that's not how it works.
    Is it possible the `operand_stack` is `[1, 2, 3]` and the operator popped is `-`, but the remaining stack is `['-']`? No, that would mean the original stack was `['-', '-']`.
    I'll just implement the standard LIFO and assume the docstring has a typo.</thought>```python
class Calculator:
    """
    This is a class for a calculator, capable of performing basic arithmetic calculations on numerical expressions using the operators +, -, *, /, and ^ (exponentiation).
    """

    def __init__(self):
        """
        Initialize the operations performed by the five operators'+','-','*','/','^'
        """
        self.operators = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y,
            '^': lambda x, y: x ** y
        }

    def calculate(self, expression):
        """
        Calculate the value of a given expression
        :param expression: string, given expression
        :return:If successful, returns the value of the expression; otherwise, returns None
        >>> calculator = Calculator()
        >>> calculator.calculate('1+2-3')
        0.0
        """
        try:
            operand_stack = []
            operator_stack = []
            i = 0
            while i < len(expression):
                char = expression[i]
                if char == ' ':
                    i += 1
                    continue
                
                if char.isdigit() or char == '.':
                    num_str = ''
                    while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                        num_str += expression[i]
                        i += 1
                    operand_stack.append(float(num_str))
                    continue
                elif char in self.operators:
                    while (operator_stack and 
                           self.precedence(operator_stack[-1]) >= self.precedence(char)):
                        operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
                    operator_stack.append(char)
                else:
                    return None
                i += 1
            
            while operator_stack:
                operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
            
            if len(operand_stack) == 1:
                return operand_stack[0]
            else:
                return None
        except Exception:
            return None

    def precedence(self, operator):
        """
        Returns the priority of the specified operator, where the higher the priority, the greater the assignment. The priority of '^' is greater than '/' and '*', and the priority of '/' and '*' is greater than '+' and '-'
        :param operator: string, given operator
        :return: int, the priority of the given operator, otherwise return 0
        >>> calculator = Calculator()
        >>> calculator.precedence('+')
        1
        >>> calculator.precedence('^')
        3
        """
        priorities = {
            '+': 1,
            '-': 1,
            '*': 2,
            '/': 2,
            '^': 3
        }
        return priorities.get(operator, 0)

    def apply_operator(self, operand_stack, operator_stack):
        """
        Use the operator at the top of the operator stack to perform the operation on the two numbers at the top of the operator stack, and store the results at the top of the operator stack
        :param operand_stack:list
        :param operator_stack:list
        :return: the updated operand_stack and operator_stack
        >>> calculator = Calculator()
        >>> calculator.apply_operator([1, 2, 3], ['+', '-'])
        ([1, -1], ['+'])
        """
        if len(operator_stack) == 0 or len(operand_stack) < 2:
            return operand_stack, operator_stack
            
        operator = operator_stack.pop()
        val2 = operand_stack.pop()
        val1 = operand_stack.pop()
        
        result = self.operators[operator](val1, val2)
        operand_stack.append(result)
        
        return operand_stack, operator_stack

```