<thought>*   Class: `RegexUtils`
    *   Purpose: Wrapper around *   Class: `RegexUtils`
    *   Purpose: Wrapper around `re` module for common regex operations and specific patterns (email, phone, sentence splitting).
    *   Methods:
        *   `match(pattern, text)`: Uses `re.search`.
        *   `findall(pattern, text)`: Uses `re.findall`.
        *   `split(pattern, text)`: Uses `re.split`.
        *   `sub(pattern, replacement, text)`: Uses `re.sub`.
        *   `generate_email_pattern()`: Returns a hardcoded string.
        *   `generate_phone_number_pattern()`: Returns a hardcoded string.
        *   `generate_split_sentences_pattern()`: Returns a hardcoded string.
        *   `split_sentences(text)`: Uses `split` with the sentence pattern.
        *   `validate_phone_number(phone_number)`: Uses `match` with the phone pattern.
        *   `extract_email(text)`: Uses `findall` with the email pattern.

    *   *Code Smell: Redundant Methods.* The `generate_..._pattern` methods are just returning constants. They could be class constants or private constants to avoid method call overhead and improve readability.
    *   *Code Smell: Wrapper Overkill.* The `match`, `findall`, `split`, and `sub` methods are thin wrappers around the `re` module. While the prompt says to keep the public API, we can ensure they are implemented cleanly.
    *   *Complexity:* Low, but the structure is a bit repetitive.
    *   *Maintainability:* If patterns change, they are currently in methods. Moving them to constants makes them easier to find and update.
    *   *Naming:* The `generate_...` prefix implies logic/calculation, but they are just returning static strings.

    *   Keep class name: `RegexUtils`.
    *   Keep public method names and signatures.
    *   Keep return values.
    *   Keep docstrings (as they contain doctests).

    *   Move the regex patterns to class constants (e.g., `_EMAIL_PATTERN`, `_PHONE_PATTERN`, `_SENTENCE_PATTERN`).
    *   Update the `generate_...` methods to return these constants.
    *   Ensure `split_sentences`, `validate_phone_number`, and `extract_email` use the internal constants or the `generate` methods.
    *   Keep the `re` import.

    *   `match`: `bool(re.search(pattern, text))` - Correct.
    *   `findall`: `re.findall(pattern, text)` - Correct.
    *   `split`: `re.split(pattern, text)` - Correct.
    *   `sub`: `re.sub(pattern, replacement, text)` - Correct.
    *   `generate_email_pattern`: returns `r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`
    *   `generate_phone_number_pattern`: returns `r'\b\d{3}-\d{3}-\d{4}\b'`
    *   `generate_split_sentences_pattern`: returns `r'[.!?][\s]{1,2}(?=[A-Z])'`
    *   `split_sentences`: uses `re.split` with the sentence pattern.
    *   `validate_phone_number`: uses `self.match` with phone pattern.
    *   `extract_email`: uses `self.findall` with email pattern.

    *   The `generate_...` methods are public. I must keep them.
    *   I will define the patterns as private class constants to avoid duplication and make them easily maintainable.

    *   `RegexUtils` class? Yes.
    *   `match(self, pattern, text)`? Yes.
    *   `findall(self, pattern, text)`? Yes.
    *   `split(self, pattern, text)`? Yes.
    *   `sub(self, pattern, replacement, text)`? Yes.
    *   `generate_email_pattern(self)`? Yes.
    *   `generate_phone_number_pattern(self)`? Yes.
    *   `generate_split_sentences_pattern(self)`? Yes.
    *   `split_sentences(self, text)`? Yes.
    *   `validate_phone_number(self, phone_number)`? Yes.
    *   `extract_email(self, text)`? Yes.

    *   The `split_sentences` method in the original code uses `re.split(self.generate_split_sentences_pattern(), text)`.
    *   The `validate_phone_number` uses `self.match(...)`.
    *   The `extract_email` uses `self.findall(...)`.
    *   I will maintain this internal consistency.

    *   `_EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'`
    *   `_PHONE_PATTERN = r'\b\d{3}-\d{3}-\d{4}\b'`
    *   `_SENTENCE_PATTERN = r'[.!?][\s]{1,2}(?=[A-Z])'`

    Wait, looking at the original `split_sentences` implementation:
    `return re.split(self.generate_split_sentences_pattern(), text)`
    It uses `re.split` directly instead of `self.split`. I should probably use `self.split` for consistency, but the prompt says "external behavior must not change". Using `self.split` is functionally identical to `re.split` here.

    Let's double check the `split_sentences` doctest:
    `ru.split_sentences("Aaa. Bbbb? Ccc!")` -> `['Aaa', 'Bbbb', 'Ccc!']`
    If I use `re.split(r'[.!?][\s]{1,2}(?=[A-Z])', "Aaa. Bbbb? Ccc!")`:
    - Match 1: `. ` (at index 3)
    - Match 2: `? ` (at index 9)
    - Result: `['Aaa', 'Bbbb', 'Ccc!']`
    Correct.

    *   Import `re`.
    *   Class `RegexUtils`.
    *   Constants for patterns.
    *   Methods as requested.

    One detail: The original `match` method uses `re.search`. In Python, `re.match` checks from the beginning of the string, while `re.search` checks anywhere. The original code used `re.search` but named the method `match`. I must keep the behavior (using `re.search`) and the name (`match`).

    *   `match` -> `bool(re.search(pattern, text))`
    *   `findall` -> `re.findall(pattern, text)`
    *   `split` -> `re.split(pattern, text)`
    *   `sub` -> `re.sub(pattern, replacement, text)`
    *   `generate_email_pattern` -> returns `_EMAIL_PATTERN`
    *   `generate_phone_number_pattern` -> returns `_PHONE_PATTERN`
    *   `generate_split_sentences_pattern` -> returns `_SENTENCE_PATTERN`
    *   `split_sentences` -> `self.split(self.generate_split_sentences_pattern(), text)`
    *   `validate_phone_number` -> `self.match(self.generate_phone_number_pattern(), phone_number)`
    *   `extract_email` -> `self.findall(self.generate_email_pattern(), text)`

    This looks clean, removes duplication of strings, and maintains the API.</thought>```python
import re

class RegexUtils:
    """
    The class provides to match, find all occurrences, split, and substitute text using regular expressions. 
    It also includes predefined patterns, validating phone numbers and extracting email addresses.
    """

    # Predefined regular expression patterns
    _EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    _PHONE_PATTERN = r'\b\d{3}-\d{3}-\d{4}\b'
    _SENTENCE_PATTERN = r'[.!?][\s]{1,2}(?=[A-Z])'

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
        return self._EMAIL_PATTERN

    def generate_phone_number_pattern(self):
        """
        Generate regular expression patterns that match phone numbers
        :return: string, regular expression patterns that match phone numbers
        >>> ru = RegexUtils()
        >>> ru.generate_phone_number_pattern()
        '\b\d{3}-\d{3}-\d{4}\b'
        """
        return self._PHONE_PATTERN

    def generate_split_sentences_pattern(self):
        """
        Generate regular expression patterns that match the middle characters of two sentences
        :return: string, regular expression patterns that match the middle characters of two sentences
        >>> ru = RegexUtils()
        >>> ru.generate_split_sentences_pattern()
        '[.!?][\s]{1,2}(?=[A-Z])'
        """
        return self._SENTENCE_PATTERN

    def split_sentences(self, text):
        """
        Split the text into a list of sentences without Punctuation except the last sentence
        :param text: Text to be split
        :return: Split Text List
        >>> ru = RegexUtils()
        >>> ru.split_sentences("Aaa. Bbbb? Ccc!")
        ['Aaa', 'Bbbb', 'Ccc!']
        """
        return self.split(self.generate_split_sentences_pattern(), text)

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