<thought>*   Class Name: `RegexUtils`
    *   Purpose: Provide utility methods for regex operations (match, findall, split, sub) and specific patterns/validators for emails, phone numbers, and sentences.
    *   Constraints: Follow PEP 8, maintainable code, no deep nesting, no unused variables, keep method signatures unchanged.

    *   `match(pattern, text)`: Check if text matches pattern. Return bool.
        *   *Implementation:* `bool(re.search(pattern, text))` or `bool(re.match(pattern, text))`. Looking at the docstring example `ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")` returns `True`. `re.search` is generally safer for "contains a match", but `re.match` checks from the start. However, the pattern has `\b`, so `re.search` is more appropriate for general "matching" unless the docstring implies a full match. Let's use `re.search`.

    *   `findall(pattern, text)`: Find all matching substrings. Return list.
        *   *Implementation:* `re.findall(pattern, text)`.

    *   `split(pattern, text)`: Split text by pattern. Return list.
        *   *Implementation:* `re.split(pattern, text)`.

    *   `sub(pattern, replacement, text)`: Replace matches with replacement string. Return string.
        *   *Implementation:* `re.sub(pattern, replacement, text)`.

    *   `generate_email_pattern()`: Return a specific email regex string.
        *   *Pattern from docstring:* `'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`

    *   `generate_phone_number_pattern()`: Return a specific phone number regex string.
        *   *Pattern from docstring:* `'\b\d{3}-\d{3}-\d{4}\b'`

    *   `generate_split_sentences_pattern()`: Return a specific sentence split regex string.
        *   *Pattern from docstring:* `'[.!?][\s]{1,2}(?=[A-Z])'`

    *   `split_sentences(text)`: Split text into sentences without punctuation except the last one.
        *   *Example:* `"Aaa. Bbbb? Ccc!"` -> `['Aaa', 'Bbbb', 'Ccc!']`.
        *   *Logic:* Use `generate_split_sentences_pattern()`. The pattern `[.!?][\s]{1,2}(?=[A-Z])` matches the punctuation and space *between* sentences.
        *   *Wait*, the example says "without Punctuation except the last sentence".
        *   If I use `re.split` with the pattern `[.!?][\s]{1,2}(?=[A-Z])`, the punctuation is consumed.
        *   Example: `"Aaa. Bbbb? Ccc!"`
        *   Split by `[.!?][\s]{1,2}(?=[A-Z])`:
            *   Match 1: `. ` (after Aaa)
            *   Match 2: `? ` (after Bbbb)
            *   Result: `['Aaa', 'Bbbb', 'Ccc!']`.
        *   This matches the example exactly.

    *   `validate_phone_number(phone_number)`: Verify if phone number is valid.
        *   *Implementation:* Use `self.generate_phone_number_pattern()` and `self.match()`.

    *   `extract_email(text)`: Extract all emails.
        *   *Implementation:* Use `self.generate_email_pattern()` and `self.findall()`.

    *   `match`: `re.search` is better because `re.match` only matches from the beginning of the string. The docstring example `ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")` works with both, but `search` is more flexible.
    *   `split_sentences`: The pattern provided in `generate_split_sentences_pattern` is `[.!?][\s]{1,2}(?=[A-Z])`.
        *   `[.!?]` matches punctuation.
        *   `[\s]{1,2}` matches 1 or 2 spaces.
        *   `(?=[A-Z])` is a positive lookahead for an uppercase letter.
        *   This means it splits *at* the punctuation and space, removing them from the resulting list, but since the last sentence doesn't have a following uppercase letter, its punctuation remains. This perfectly matches the requirement.

    *   PEP 8: Use 4 spaces, clear naming, appropriate spacing.
    *   Maintainability: Use the helper methods (`generate_...`) inside the specific logic methods (`validate_...`, `extract_...`, `split_sentences`).

    *   `match`: `return bool(re.search(pattern, text))`
    *   `findall`: `return re.findall(pattern, text)`
    *   `split`: `return re.split(pattern, text)`
    *   `sub`: `return re.sub(pattern, replacement, text)`
    *   `generate_email_pattern`: `return r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`
    *   `generate_phone_number_pattern`: `return r'\b\d{3}-\d{3}-\d{4}\b'`
    *   `generate_split_sentences_pattern`: `return r'[.!?][\s]{1,2}(?=[A-Z])'`
    *   `split_sentences`: `return re.split(self.generate_split_sentences_pattern(), text)`
    *   `validate_phone_number`: `return self.match(self.generate_phone_number_pattern(), phone_number)`
    *   `extract_email`: `return self.findall(self.generate_email_pattern(), text)`

    *   `match` docstring: `ru.match(r'\b\d{3}-\d{3}-\d{4}\b', "123-456-7890")` -> `True`.
    *   `findall` docstring: `ru.findall(r'\b\d{3}-\d{3}-\d{4}\b', "...")` -> `['123-456-7890', '876-286-9876', '987-762-9767']`.
    *   `split` docstring: `ru.split(r'\b\d{3}-\d{3}-\d{4}\b', "...")` -> `['', ' abiguygusu ', ' kjgufwycs ', '']`.
    *   `sub` docstring: `ru.sub(r'\b\d{3}-\d{3}-\d{4}\b', 'phone num', "...")` -> `'phone num abiguygusu phone num kjgufwycs phone num'`.
    *   `generate_email_pattern` docstring: `'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`.
    *   `generate_phone_number_pattern` docstring: `'\b\d{3}-\d{3}-\d{4}\b'`.
    *   `generate_split_sentences_pattern` docstring: `'[.!?][\s]{1,2}(?=[A-Z])'`.
    *   `split_sentences` docstring: `"Aaa. Bbbb? Ccc!"` -> `['Aaa', 'Bbbb', 'Ccc!']`.
    *   `validate_phone_number` docstring: `"123-456-7890"` -> `True`.
    *   `extract_email` docstring: `"abcdefg@163.com ..."` -> `['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com']`.

    *Self-Correction on `match`:*
    The docstring says "Check if the text matches the regular expression". In Python, `re.match` checks from the start, `re.fullmatch` checks the whole string, and `re.search` checks anywhere. Given the pattern `\b\d{3}-\d{3}-\d{4}\b`, `re.search` is the most standard way to implement a "contains match" or "matches pattern" utility.

    *Self-Correction on `split_sentences`:*
    The pattern `[.!?][\s]{1,2}(?=[A-Z])` will split the string.
    Example: `"Aaa. Bbbb? Ccc!"`
    1. Find `. ` (followed by B). Split. Result: `['Aaa', 'Bbbb? Ccc!']`
    2. Find `? ` (followed by C). Split. Result: `['Aaa', 'Bbbb', 'Ccc!']`
    This matches the expected output.

    *Self-Correction on `generate_email_pattern`:*
    The docstring shows `'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`. I should return exactly this string.

    *Self-Correction on `generate_phone_number_pattern`:*
    The docstring shows `'\b\d{3}-\d{3}-\d{4}\b'`. I should return exactly this string.

    *Self-Correction on `generate_split_sentences_pattern`:*
    The docstring shows `'[.!?][\s]{1,2}(?=[A-Z])'`. I should return exactly this string.</thought>```python
import re

class RegexUtils:
    """
    The class provides to match, find all occurrences, split, and substitute text using regular expressions. 
    It also includes predefined patterns, validating phone numbers and extracting email addresses.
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
        pattern = self.generate_split_sentences_pattern()
        return re.split(pattern, text)

    def validate_phone_number(self, phone_number):
        """
        Verify if the phone number is valid
        :param phone_number: Phone number to be verified
        :return: True or False, indicating whether the phone number is valid
        >>> ru = RegexUtils()
        >>> ru.validate_phone_number("123-456-7890")
        True
        """
        pattern = self.generate_phone_number_pattern()
        return self.match(pattern, phone_number)

    def extract_email(self, text):
        """
        Extract all email addresses from the text
        :param text: string, input text
        :return: list of string, All extracted email addresses
        >>> ru = RegexUtils()
        >>> ru.extract_email("abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com")
        ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com']
        """
        pattern = self.generate_email_pattern()
        return self.findall(pattern, text)
```