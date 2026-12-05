<thought>*   Class Name:*   Class Name: `RegexUtils`
    *   Purpose: Provide utility methods for regex operations (match, findall, split, sub) and specific patterns/validators for emails, phone numbers, and sentences.
    *   Import: `import re`

    *   `match(self, pattern, text)`:
        *   Goal: Check if text matches the pattern.
        *   Implementation: `re.search(pattern, text)` or `re.match(pattern, text)`. Looking at the docstring example `ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")` returns `True`. `re.search` is generally safer for "contains" or "matches" unless it must start at the beginning. However, the docstring says "Check if the text matches". Usually, in Python, `re.fullmatch` checks the whole string, `re.match` checks the start, and `re.search` checks anywhere. Given the `\b` boundaries in the example, `re.search` is the most appropriate to return a boolean.
        *   Return: `bool(re.search(pattern, text))`

    *   `findall(self, pattern, text)`:
        *   Goal: Find all matching substrings.
        *   Implementation: `re.findall(pattern, text)`.
        *   Return: `list of strings`.

    *   `split(self, pattern, text)`:
        *   Goal: Split text based on pattern.
        *   Implementation: `re.split(pattern, text)`.
        *   Return: `list of strings`.

    *   `sub(self, pattern, replacement, text)`:
        *   Goal: Replace matches with a string.
        *   Implementation: `re.sub(pattern, replacement, text)`.
        *   Return: `string`.

    *   `generate_email_pattern(self)`:
        *   Goal: Return a specific regex string for emails.
        *   Expected return: `r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`

    *   `generate_phone_number_pattern(self)`:
        *   Goal: Return a specific regex string for phone numbers.
        *   Expected return: `r'\b\d{3}-\d{3}-\d{4}\b'`

    *   `generate_split_sentences_pattern(self)`:
        *   Goal: Return a specific regex string for splitting sentences.
        *   Expected return: `r'[.!?][\s]{1,2}(?=[A-Z])'`

    *   `split_sentences(self, text)`:
        *   Goal: Split text into sentences without punctuation except the last sentence.
        *   Example: `"Aaa. Bbbb? Ccc!"` -> `['Aaa', 'Bbbb', 'Ccc!']`.
        *   Logic: Use the pattern from `generate_split_sentences_pattern()`.
        *   The pattern `[.!?][\s]{1,2}(?=[A-Z])` matches the punctuation and space *between* sentences.
        *   If we use `re.split` with this pattern, it will split at those points.
        *   Wait, the example says "without Punctuation except the last sentence".
        *   If I split `"Aaa. Bbbb? Ccc!"` using `[.!?][\s]{1,2}(?=[A-Z])`, I get `['Aaa', 'Bbbb', 'Ccc!']`.
        *   Let's check:
            *   `re.split(r'[.!?][\s]{1,2}(?=[A-Z])', "Aaa. Bbbb? Ccc!")`
            *   Match 1: `. ` (at index 3).
            *   Match 2: `? ` (at index 9).
            *   Result: `['Aaa', 'Bbbb', 'Ccc!']`.
        *   This matches the docstring example perfectly.

    *   `validate_phone_number(self, phone_number)`:
        *   Goal: Verify if phone number is valid.
        *   Implementation: Use `self.match` with `self.generate_phone_number_pattern()`.
        *   Return: `bool`.

    *   `extract_email(self, text)`:
        *   Goal: Extract all emails.
        *   Implementation: Use `self.findall` with `self.generate_email_pattern()`.
        *   Return: `list of strings`.

    *   `match`: `bool(re.search(pattern, text))`
    *   `findall`: `re.findall(pattern, text)`
    *   `split`: `re.split(pattern, text)`
    *   `sub`: `re.sub(pattern, replacement, text)`
    *   `generate_email_pattern`: return `r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`
    *   `generate_phone_number_pattern`: return `r'\b\d{3}-\d{3}-\d{4}\b'`
    *   `generate_split_sentences_pattern`: return `r'[.!?][\s]{1,2}(?=[A-Z])'`
    *   `split_sentences`: `re.split(self.generate_split_sentences_pattern(), text)`
    *   `validate_phone_number`: `self.match(self.generate_phone_number_pattern(), phone_number)`
    *   `extract_email`: `self.findall(self.generate_email_pattern(), text)`

    *   `match` example: `ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")` -> `True`. `re.search` works.
    *   `findall` example: `ru.findall(r'\b\d{3}-\d{3}-\d{4}\b', "...")` -> `['123-456-7890', '876-286-9876', '987-762-9767']`. `re.findall` works.
    *   `split` example: `ru.split(r'\b\d{3}-\d{3}-\d{4}\b', "...")` -> `['', ' abiguygusu ', ' kjgufwycs ', '']`. `re.split` works.
    *   `sub` example: `ru.sub(r'\b\d{3}-\d{3}-\d{4}\b', 'phone num', "...")` -> `'phone num abiguygusu phone num kjgufwycs phone num'`. `re.sub` works.
    *   `generate_email_pattern`: returns the exact string.
    *   `generate_phone_number_pattern`: returns the exact string.
    *   `generate_split_sentences_pattern`: returns the exact string.
    *   `split_sentences`: `"Aaa. Bbbb? Ccc!"` -> `['Aaa', 'Bbbb', 'Ccc!']`. `re.split` with the pattern works.
    *   `validate_phone_number`: `"123-456-7890"` -> `True`.
    *   `extract_email`: `"abcdefg@163.com ..."` -> `['abcdefg@163.com', ... ]`.

    *   Ensure all method signatures are identical.
    *   Ensure all docstrings are preserved.
    *   Ensure `import re` is at the top.</thought>```python
import re

class RegexUtils:
    """
    The class provides to match, find all occurrences, split, and substitute text using regular expressions. It also includes predefined patterns, validating phone numbers and extracting email addresses.
    """

    def match(self, pattern, text):
        """
        Check if the text matches the regular expression
        :param pattern: string, Regular expression pattern
        :param text: string, Text to match
        :return: True or False, representing whether the text matches the regular expression or not
        >>> ru = RegexUtils()
        >>> ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")
        True
        """
        return bool(re.search(pattern, text))

    def findall(self, pattern, text):
        """
        Find all matching substrings and return a list of all matching substrings
        :param pattern: string, Regular expression pattern
        :param text: string, Text to match
        :return: list of string, List of all matching substrings
        >>> ru = RegexUtils()
        >>> ru.findall(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        ['123-456-7890', '876-286-9876', '987-762-9767']
        """
        return re.findall(pattern, text)

    def split(self, pattern, text):
        """
        Split text based on regular expression patterns and return a list of substrings
        :param pattern: string, Regular expression pattern
        :param text: string, Text to be split
        :return: list of string, List of substrings after splitting
        >>> ru = RegexUtils()
        >>> ru.split(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        ['', ' abiguygusu ', ' kjgufwycs ', '']
        """
        return re.split(pattern, text)

    def sub(self, pattern, replacement, text):
        """
        Replace the substring matched by a regular expression with the specified string
        :param pattern: string, Regular expression pattern
        :param replacement: Text to replace with
        :param text: string, Text to be replaced
        :return: string, Text after replacement
        >>> ru = RegexUtils()
        >>> ru.sub(r'\b\d{3}-\d{3}-\d{4}\b', 'phone num',  "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        'phone num abiguygusu phone num kjgufwycs phone num'
        """
        return re.sub(pattern, replacement, text)

    def generate_email_pattern(self):
        """
        Generate regular expression patterns that match email addresses
        :return: string, regular expression patterns that match email addresses
        >>> ru = RegexUtils()
        >>> ru.generate_email_pattern()
        '\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        """
        return r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

    def generate_phone_number_pattern(self):
        """
        Generate regular expression patterns that match phone numbers
        :return: string, regular expression patterns that match phone numbers
        >>> ru = RegexUtils()
        >>> ru.generate_phone_number_pattern()
        '\b\d{3}-\d{3}-\d{4}\b'
        """
        return r'\b\d{3}-\d{3}-\d{4}\b'

    def generate_split_sentences_pattern(self):
        """
        Generate regular expression patterns that match the middle characters of two sentences
        :return: string, regular expression patterns that match the middle characters of two sentences
        >>> ru = RegexUtils()
        >>> ru.generate_split_sentences_pattern()
        '[.!?][\s]{1,2}(?=[A-Z])'
        """
        return r'[.!?][\s]{1,2}(?=[A-Z])'

    def split_sentences(self, text):
        """
        Split the text into a list of sentences without Punctuation except the last sentence
        :param text: Text to be split
        :return: Split Text List
        >>> ru = RegexUtils()
        >>> ru.split_sentences("Aaa. Bbbb? Ccc!")
        ['Aaa', 'Bbbb', 'Ccc!']
        """
        return re.split(self.generate_split_sentences_pattern(), text)

    def validate_phone_number(self, phone_number):
        """
        Verify if the phone number is valid
        :param phone_number: Phone number to be verified
        :return: True or False, indicating whether the phone number is valid
        >>> ru = RegexUtils()
        >>> ru.validate_phone_number("123-456-7890")
        True
        """
        return self.match(self.generate_phone_number_pattern(), phone_number)

    def extract_email(self, text):
        """
        Extract all email addresses from the text
        :param text: string, input text
        :return: list of string, All extracted email addresses
        >>> ru = RegexUtils()
        >>> ru.extract_email("abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com")
        ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com']
        """
        return self.findall(self.generate_email_pattern(), text)
```