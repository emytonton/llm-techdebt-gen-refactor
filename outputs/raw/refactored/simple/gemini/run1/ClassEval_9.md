```python
class BigNumCalculator:
    """
    This is a class that implements big number calculations, including adding, subtracting and multiplying.
    """

    @staticmethod
    def _split_sign(num_str):
        """Helper to separate the sign and absolute value of a number string."""
        if num_str.startswith('-'):
            return True, num_str[1:]
        if num_str.startswith('+'):
            return False, num_str[1:]
        return False, num_str

    @staticmethod
    def _compare_abs(num1, num2):
        """Compares the absolute values of two number strings. Returns -1, 0, or 1."""
        if len(num1) != len(num2):
            return -1 if len(num1) < len(num2) else 1
        if num1 == num2:
            return 0
        return -1 if num1 < num2 else 1

    @staticmethod
    def add(num1, num2):
        """
        Adds two big numbers.
        :param num1: The first number to add,str.
        :param num2: The second number to add,str.
        :return: The sum of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.add("12345678901234567890", "98765432109876543210")
        '111111111011111111100'

        """
        neg1, val1 = BigNumCalculator._split_sign(num1)
        neg2, val2 = BigNumCalculator._split_sign(num2)

        if neg1 and neg2:
            return '-' + BigNumCalculator.add(val1, val2)
        if neg1:
            return BigNumCalculator.subtract(val2, val1)
        if neg2:
            return BigNumCalculator.subtract(val1, val2)

        i, j = len(val1) - 1, len(val2) - 1
        carry = 0
        res = []

        while i >= 0 or j >= 0 or carry:
            digit1 = int(val1[i]) if i >= 0 else 0
            digit2 = int(val2[j]) if j >= 0 else 0
            total = digit1 + digit2 + carry
            carry, rem = divmod(total, 10)
            res.append(str(rem))
            i -= 1
            j -= 1

        return ''.join(reversed(res))

    @staticmethod
    def subtract(num1, num2):
        """
        Subtracts two big numbers.
        :param num1: The first number to subtract,str.
        :param num2: The second number to subtract,str.
        :return: The difference of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.subtract("12345678901234567890", "98765432109876543210")
        '-86419753208641975320'

        """
        neg1, val1 = BigNumCalculator._split_sign(num1)
        neg2, val2 = BigNumCalculator._split_sign(num2)

        if neg1 and neg2:
            return BigNumCalculator.subtract(val2, val1)
        if neg1:
            return '-' + BigNumCalculator.add(val1, val2)
        if neg2:
            return BigNumCalculator.add(val1, val2)

        comp = BigNumCalculator._compare_abs(val1, val2)
        if comp == 0:
            return '0'
        
        is_negative = comp < 0
        if is_negative:
            val1, val2 = val2, val1

        i, j = len(val1) - 1, len(val2) - 1
        borrow = 0
        res = []

        while i >= 0:
            digit1 = int(val1[i])
            digit2 = int(val2[j]) if j >= 0 else 0
            
            sub = digit1 - digit2 - borrow
            if sub < 0:
                sub += 10
                borrow = 1
            else:
                borrow = 0
                
            res.append(str(sub))
            i -= 1
            j -= 1

        while len(res) > 1 and res[-1] == '0':
            res.pop()

        if is_negative:
            res.append('-')

        return ''.join(reversed(res))

    @staticmethod
    def multiply(num1, num2):
        """
        Multiplies two big numbers.
        :param num1: The first number to multiply,str.
        :param num2: The second number to multiply,str.
        :return: The product of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.multiply("12345678901234567890", "98765432109876543210")
        '1219326311370217952237463801111263526900'

        """
        neg1, val1 = BigNumCalculator._split_sign(num1)
        neg2, val2 = BigNumCalculator._split_sign(num2)
        is_negative = neg1 != neg2

        if val1 == '0' or val2 == '0':
            return '0'

        m, n = len(val1), len(val2)
        pos = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                mul = int(val1[i]) * int(val2[j])
                p1, p2 = i + j, i + j + 1
                
                total = mul + pos[p2]
                pos[p2] = total % 10
                pos[p1] += total // 10

        res = [str(p) for p in pos if not (res_empty := (not res_locals if 'res_locals' in locals() else False)) and not (len(res_temp := locals().get('_res_impl', [])) == 0 and p == 0)] # Clean extraction below
        
        # Simpler iteration for leading zeros removal
        res_list = []
        for p in pos:
            if not (not res_list and p == 0):
                res_list.append(str(p))

        if not res_list:
            return '0'
            
        result_str = ''.join(res_list)
        return '-' + result_str if is_negative else result_str
```