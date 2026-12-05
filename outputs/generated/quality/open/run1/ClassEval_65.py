class NumberWordFormatter:
    """
    This is a class that provides to convert numbers into their corresponding English word representation, 
    including handling the conversion of both the integer and decimal parts, and incorporating 
    appropriate connectors and units.
    """

    def __init__(self):
        """
        Initialize NumberWordFormatter object.
        """
        self.NUMBER = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
        self.NUMBER_TEEN = ["TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN",
                            "EIGHTEEN", "NINETEEN"]
        self.NUMBER_TEN = ["TEN", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"]
        self.NUMBER_MORE = ["", "THOUSAND", "MILLION", "BILLION"]
        self.NUMBER_SUFFIX = ["k", "w", "", "m", "", "", "b", "", "", "t", "", "", "p", "", "", "e"]

    def format(self, x):
        """
        Converts a number into words format
        :param x: int or float, the number to be converted into words format
        :return: str, the number in words format
        >>> formatter = NumberWordFormatter()
        >>> formatter.format(123456)
        "ONE HUNDRED AND TWENTY THREE THOUSAND FOUR HUNDRED AND FIFTY SIX ONLY"
        """
        return self.format_string(str(x))

    def format_string(self, x):
        """
        Converts a string representation of a number into words format
        :param x: str, the string representation of a number
        :return: str, the number in words format
        >>> formatter = NumberWordFormatter()
        >>> formatter.format_string("123456")
        "ONE HUNDRED AND TWENTY THREE THOUSAND FOUR HUNDRED AND FIFTY SIX ONLY"
        """
        if not x:
            return ""

        # Handle negative numbers
        prefix = ""
        if x.startswith('-'):
            prefix = "MINUS "
            x = x[1:]

        # Split integer and decimal parts
        if '.' in x:
            integer_part, decimal_part = x.split('.')
        else:
            integer_part, decimal_part = x, ""

        # Process integer part
        if not integer_part or integer_part == "0":
            int_words = "ZERO"
        else:
            chunks = []
            temp_int = integer_part
            while len(temp_int) > 0:
                chunks.append(temp_int[-3:])
                temp_int = temp_int[:-3]

            words_list = []
            for i in range(len(chunks)):
                chunk_word = self.trans_three(chunks[i])
                if chunk_word:
                    magnitude = self.parse_more(i)
                    words_list.append(f"{chunk_word} {magnitude}".strip())

            int_words = " ".join(reversed(words_list))
            if not int_words:
                int_words = "ZERO"

        # Process decimal part
        dec_words = ""
        if decimal_part:
            digits = []
            for d in decimal_part:
                val = int(d)
                digits.append(self.NUMBER[val] if val != 0 else "ZERO")
            dec_words = " POINT " + " ".join(digits)

        return f"{prefix}{int_words}{dec_words} ONLY"

    def trans_two(self, s):
        """
        Converts a two-digit number into words format
        :param s: str, the two-digit number
        :return: str, the number in words format
        >>> formatter = NumberWordFormatter()
        >>> formatter.trans_two("23")
        "TWENTY THREE"
        """
        n = int(s)
        if n == 0:
            return ""
        if 10 <= n <= 19:
            return self.NUMBER_TEEN[n - 10]
        if n >= 20:
            tens = n // 10
            ones = n % 10
            res = self.NUMBER_TEN[tens - 1]
            if ones > 0:
                res += " " + self.NUMBER[ones]
            return res
        return self.NUMBER[n]

    def trans_three(self, s):
        """
        Converts a three-digit number into words format
        :param s: str, the three-digit number
        :return: str, the number in words format
        >>> formatter = NumberWordFormatter()
        >>> formatter.trans_three("123")
        "ONE HUNDRED AND TWENTY THREE"
        """
        n = int(s)
        if n == 0:
            return ""
        hundreds = n // 100
        remainder = n % 100
        if hundreds > 0:
            res = self.NUMBER[hundreds] + " HUNDRED"
            if remainder > 0:
                res += " AND " + self.trans_two(str(remainder).zfill(2))
            return res
        return self.trans_two(str(remainder).zfill(2))

    def parse_more(self, i):
        """
        Parses the thousand/million/billion suffix based on the index
        :param i: int, the index representing the magnitude (thousand, million, billion)
        :return: str, the corresponding suffix for the magnitude
        >>> formatter = NumberWordFormatter()
        >>> formatter.parse_more(1)
        "THOUSAND"
        """
        if 0 <= i < len(self.NUMBER_MORE):
            return self.NUMBER_MORE[i]
        return ""
