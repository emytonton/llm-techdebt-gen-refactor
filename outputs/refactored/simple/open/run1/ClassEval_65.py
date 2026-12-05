class NumberWordFormatter:
    """
    This is a class that provides to convert numbers into their corresponding English word representation, 
    including handling the conversion of both the integer and decimal parts, and incorporating 
    appropriate connectors and units.
    """

    # Class constants to reduce instance overhead and improve maintainability
    NUMBERS = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
    TEENS = ["TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN", "EIGHTEEN", "NINETEEN"]
    TENS = ["TEN", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"]
    MAGNITUDES = ["", "THOUSAND", "MILLION", "BILLION"]

    def __init__(self):
        """
        Initialize NumberWordFormatter object.
        """
        # Maintaining attributes for backward compatibility if accessed externally, 
        # though class constants are preferred.
        self.NUMBER = self.NUMBERS
        self.NUMBER_TEEN = self.TEENS
        self.NUMBER_TEN = self.TENS
        self.NUMBER_MORE = self.MAGNITUDES

    def format(self, x):
        """
        Converts a number into words format
        :param x: int or float, the number to be converted into words format
        :return: str, the number in words format
        """
        return self.format_string(str(x))

    def format_string(self, x):
        """
        Converts a string representation of a number into words format
        :param x: str, the string representation of a number
        :return: str, the number in words format
        """
        if x in ("0", "0.0"):
            return "ZERO ONLY"

        parts = x.split('.')
        int_part = parts[0]
        dec_part = parts[1] if len(parts) > 1 else None

        is_negative = int_part.startswith('-')
        if is_negative:
            int_part = int_part[1:]

        if not int_part or int_part == "0":
            int_words = "ZERO"
        else:
            # Pad integer part to be a multiple of 3 for chunking
            padded_int = int_part.zfill((len(int_part) + 2) // 3 * 3)
            chunks = [padded_int[i:i+3] for i in range(0, len(padded_int), 3)]
            
            words = []
            for i, chunk in enumerate(chunks):
                chunk_val = int(chunk)
                if chunk_val > 0:
                    magnitude_idx = len(chunks) - 1 - i
                    chunk_word = self.trans_three(chunk)
                    magnitude_word = self.parse_more(magnitude_idx)
                    
                    combined = f"{chunk_word} {magnitude_word}".strip()
                    words.append(combined)
            int_words = " ".join(words)

        res = f"NEGATIVE {int_words}" if is_negative else int_words

        if dec_part:
            dec_words = [self.NUMBERS[int(d)] if int(d) != 0 else "ZERO" for d in dec_part]
            res += f" POINT {' '.join(dec_words)}"

        return f"{res.strip()} ONLY"

    def trans_two(self, s):
        """
        Converts a two-digit number into words format
        :param s: str, the two-digit number
        :return: str, the number in words format
        """
        n = int(s)
        if 10 <= n <= 19:
            return self.TEENS[n - 10]
        if n < 10:
            return self.NUMBERS[n]
        
        tens_idx = (n // 10) - 1
        ones_idx = n % 10
        res = self.TENS[tens_idx]
        if ones_idx != 0:
            res += f" {self.NUMBERS[ones_idx]}"
        return res

    def trans_three(self, s):
        """
        Converts a three-digit number into words format
        :param s: str, the three-digit number
        :return: str, the number in words format
        """
        n = int(s)
        hundreds = n // 100
        remainder = n % 100
        
        if hundreds > 0:
            res = f"{self.NUMBERS[hundreds]} HUNDRED"
            if remainder > 0:
                res += f" AND {self.trans_two(str(remainder))}"
            return res
        
        return self.trans_two(s)

    def parse_more(self, i):
        """
        Parses the thousand/million/billion suffix based on the index
        :param i: int, the index representing the magnitude (thousand, million, billion)
        :return: str, the corresponding suffix for the magnitude
        """
        if 0 <= i < len(self.MAGNITUDES):
            return self.MAGNITUDES[i]
        return ""
