```python
class BigNumCalculator:
    """
    This is a class that implements big number calculations, including adding, subtracting and multiplying.
    """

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
        # Handle signs
        if num1.startswith('-') and num2.startswith('-'):
            return '-' + BigNumCalculator.add(num1[1:], num2[1:])
        elif num1.startswith('-'):
            return BigNumCalculator.subtract(num2, num1[1:])
        elif num2.startswith('-'):
            return BigNumCalculator.subtract(num1, num2[1:])

        i = len(num1) - 1
        j = len(num2) - 1
        carry = 0
        res = []

        while i >= 0 or j >= 0 or carry:
            digit1 = int(num1[i]) if i >= 0 else 0
            digit2 = int(num2[j]) if j >= 0 else 0
            total = digit1 + digit2 + carry
            carry = total // 10
            res.append(str(total % 10))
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
        # Handle signs
        if num1.startswith('-') and num2.startswith('-'):
            return BigNumCalculator.subtract(num2[1:], num1[1:])
        elif num1.startswith('-'):
            return '-' + BigNumCalculator.add(num1[1:], num2)
        elif num2.startswith('-'):
            return BigNumCalculator.add(num1, num2[1:])

        # Compare absolute values to determine sign and order
        def compare(a, b):
            if len(a) != len(b):
                return len(a) - len(b)
            if a == b:
                return 0
            return 1 if a > b else -1

        comp = compare(num1, num2)
        if comp == 0:
            return '0'
        
        is_negative = False
        if comp < 0:
            is_negative = True
            num1, num2 = num2, num1

        i = len(num1) - 1
        j = len(num2) - 1
        borrow = 0
        res = []

        while i >= 0:
            digit1 = int(num1[i])
            digit2 = int(num2[j]) if j >= 0 else 0
            
            sub = digit1 - digit2 - borrow
            if sub < 0:
                sub += 10
                borrow = 1
            else:
                borrow = 0
                
            res.append(str(sub))
            i -= 1
            j -= 1

        # Remove leading zeros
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
        if num1 == '0' or num2 == '0':
            return '0'

        is_negative = False
        if num1.startswith('-'):
            is_negative = not is_negative
            num1 = num1[1:]
        if num2.startswith('-'):
            is_negative = not is_negative
            num2 = num2[1:]

        m = len(num1)
        n = len(num2)
        pos = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                p1 = i + j
                p2 = i + j + 1
                
                total = mul + pos[p2]
                pos[p2] = total % 10
                pos[p1] += total // 10

        # Convert to string and remove leading zeros
        res = []
        for p in pos:
            if not (len(res) == 0 and p == 0):
                res.append(str(p))
                
        if not res:
            return '0'
            
        result_str = ''.join(res)
        return '-' + result_str if is_negative else result_str
```