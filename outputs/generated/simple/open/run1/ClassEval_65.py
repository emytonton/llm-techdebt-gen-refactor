class NumberWordFormatter:
    """
    This is a class that provides to convert numbers into their corresponding English word representation, including handling the conversion of both the integer and decimal parts, and incorporating appropriate connectors and units.
    """

    def __init__(self):
        """
        Initialize NumberWordFormatter object.
        """
        self.NUMBER = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
        self.NUMBER_TEEN = ["TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN",
                            "EIGHTEEN",
                            "NINETEEN"]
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
        if x == "0" or x == "0.0":
            return "ZERO ONLY"

        parts = x.split('.')
        int_part = parts[0]
        dec_part = parts[1] if len(parts) > 1 else None

        is_negative = False
        if int_part.startswith('-'):
            is_negative = True
            int_part = int_part[1:]

        if int_part == "0" or not int_part:
            int_words = "ZERO"
        else:
            # Pad integer part to be a multiple of 3 for chunking
            temp_int = int_part
            while len(temp_int) % 3 != 0:
                temp_int = '0' + temp_int
            
            chunks = [temp_int[i:i+3] for i in range(0, len(temp_int), 3)]
            words = []
            for i in range(len(chunks)):
                chunk_val = int(chunks[i])
                if chunk_val > 0:
                    magnitude_idx = len(chunks) - 1 - i
                    chunk_word = self.trans_three(chunks[i])
                    magnitude_word = self.parse_more(magnitude_idx)
                    words.append(chunk_word + (" " + magnitude_word if magnitude_word else ""))
            int_words = " ".join(words)

        res = ("NEGATIVE " if is_negative else "") + int_words

        if dec_part:
            dec_words = []
            for digit in dec_part:
                d = int(digit)
                dec_words.append("ZERO" if d == 0 else self.NUMBER[d])
            res += " POINT " + " ".join(dec_words)

        return res.strip() + " ONLY"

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
        if 10 <= n <= 19:
            return self.NUMBER_TEEN[n - 10]
        if n < 10:
            return self.NUMBER[n]
        
        tens = n // 10
        ones = n % 10
        res = self.NUMBER_TEN[tens - 1]
        if ones != 0:
            res += " " + self.NUMBER[ones]
        return res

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
        hundreds = n // 100
        remainder = n % 100
        res = ""
        if hundreds > 0:
            res += self.NUMBER[hundreds] + " HUNDRED"
            if remainder > 0:
                res += " AND " + self.trans_two(str(remainder).zfill(2))
        else:
            res = self.trans_two(s.zfill(2))
        return res.strip()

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
