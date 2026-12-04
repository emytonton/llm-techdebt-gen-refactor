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
        if num1.startswith('-'):
            return BigNumCalculator.subtract(num2, num1[1:])
        if num2.startswith('-'):
            return BigNumCalculator.subtract(num1, num2[1:])

        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:
            digit1 = int(num1[i]) if i >= 0 else 0
            digit2 = int(num2[j]) if j >= 0 else 0
            total = digit1 + digit2 + carry
            carry = total // 10
            result.append(str(total % 10))
            i -= 1
            j -= 1

        return ''.join(reversed(result))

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
        if num1.startswith('-'):
            return '-' + BigNumCalculator.add(num1[1:], num2)
        if num2.startswith('-'):
            return BigNumCalculator.add(num1, num2[1:])

        # Compare absolute values to determine which is larger
        def compare(s1, s2):
            if len(s1) != len(s2):
                return len(s1) - len(s2)
            if s1 == s2:
                return 0
            return 1 if s1 > s2 else -1

        cmp = compare(num1, num2)
        if cmp == 0:
            return '0'
        
        sign = ''
        if cmp < 0:
            num1, num2 = num2, num1
            sign = '-'

        i, j = len(num1) - 1, len(num2) - 1
        borrow = 0
        result = []

        while i >= 0:
            digit1 = int(num1[i])
            digit2 = int(num2[j]) if j >= 0 else 0
            
            sub = digit1 - digit2 - borrow
            if sub < 0:
                sub += 10
                borrow = 1
            else:
                borrow = 0
                
            result.append(str(sub))
            i -= 1
            j -= 1

        # Remove leading zeros
        while len(result) > 1 and result[-1] == '0':
            result.pop()

        return sign + ''.join(reversed(result))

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

        sign = ''
        if num1.startswith('-') and not num2.startswith('-'):
            sign = '-'
            num1 = num1[1:]
        elif not num1.startswith('-') and num2.startswith('-'):
            sign = '-'
            num2 = num2[1:]
        elif num1.startswith('-') and num2.startswith('-'):
            num1 = num1[1:]
            num2 = num2[1:]

        n, m = len(num1), len(num2)
        result = [0] * (n + m)

        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                p1, p2 = i + j, i + j + 1
                total = mul + result[p2]

                result[p2] = total % 10
                result[p1] += total // 10

        # Convert result array to string, skipping leading zeros
        res_str = ''.join(map(str, result)).lstrip('0')
        return (sign + res_str) if res_str else '0'
```