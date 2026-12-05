<thought>*   Class name: `SplitSentence`
    *   Method 1: `split_sentences(self, sentences_string)`
        *   Goal: Split a string into a list of sentences.
        *   Sentence delimiters: `.` or `?` followed by a space.
        *   Exception: "Mr." should not be treated as a sentence end.
        *   Example: `"aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?"` -> `['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']`
    *   Method 2: `count_words(self, sentence)`
        *   Goal: Count words in a sentence.
        *   Definition of word: Separated by spaces; punctuation marks and numbers are *not* counted as words.
        *   Example: `"abc def"` -> `2`
    *   Method 3: `process_text_file(self, sentences_string)`
        *   Goal: Find the number of words in the longest sentence.
        *   Example: `"aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?"` -> `4`

    *   *Requirement:* Split by `.` or `?` followed by a space.
    *   *Constraint:* "Mr." should not trigger a split.
    *   *Regex approach:*
        *   A simple split on `[.?!]\s` might work, but we need to keep the delimiter.
        *   Wait, the example shows the delimiter is kept: `['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']`.
        *   To keep the delimiter, we can use a lookbehind or a capturing group with `re.split`.
        *   However, the "Mr." constraint is tricky. "Mr." ends with a dot. If it's followed by a space, a naive split would break it.
        *   Regex for "not Mr.": We can use a negative lookbehind `(?<!Mr)`.
        *   Regex pattern: `(?<!Mr)[.?]\s`
        *   Wait, if I use `re.split`, the delimiter is removed. I need to keep it.
        *   Better approach: Use `re.findall` or a regex that matches the sentence including the punctuation.
        *   Pattern: `.*?[.?](?:\s|$)`
        *   But wait, the "Mr." constraint: `(?:(?<!Mr)[.?])`
        *   Let's refine: `.*?(?:(?<!Mr)[.?])(?:\s|$)`
        *   Wait, if the string is "Mr. Smith went home.", the `(?<!Mr)` will prevent the split at "Mr.".
        *   Let's try: `re.split(r'(?<=[.?])\s+(?<!Mr\.\s)', sentences_string)`? No, lookbehind for "Mr." needs to be before the dot.
        *   Correct logic for "Mr.": The dot after "Mr" should not be treated as a sentence end.
        *   Regex: `(?<!Mr\.)[.?!](?=\s|$)`
        *   To keep the punctuation, we can use `re.split` with a capturing group or just find all matches.
        *   Actually, the simplest way to split while keeping the delimiter is to use a lookbehind: `re.split(r'(?<=[.?])\s+', sentences_string)`.
        *   To handle "Mr.", we need to ensure the dot is not preceded by "Mr".
        *   Regex: `(?<!Mr\.)(?<=[.?])\s+`
        *   Wait, `(?<=[.?])` is a lookbehind. `(?<!Mr\.)` is also a lookbehind.
        *   Let's test: `re.split(r'(?<!Mr\.)(?<=[.?])\s+', "Mr. Smith went home. He is nice.")`
        *   Result: `['Mr. Smith went home.', 'He is nice.']`
        *   This looks correct.

    *   *Requirement:* Count words. Words are separated by spaces. Punctuation and numbers are not counted.
    *   *Definition of "word":* Usually, this means a sequence of alphabetic characters.
    *   *Implementation:*
        1.  Split the sentence by spaces: `sentence.split()`.
        2.  For each token, check if it's a "word".
        3.  What constitutes a "word"? "punctuation marks and numbers are not counted".
        4.  Does "word123" count? Usually, if it contains numbers, it's not a pure word. Or does it mean tokens that are *only* punctuation/numbers are ignored?
        5.  Docstring says: "punctuation marks and numbers are not counted as words".
        6.  Let's use `re.findall(r'[a-zA-Z]+', token)` or simply check if the token contains at least one alphabetic character and no digits/punctuation?
        7.  Actually, the most standard interpretation of "punctuation and numbers are not counted" in these types of exercises is that a word must consist of alphabetic characters.
        8.  Let's try: `len([w for w in sentence.split() if w.isalpha()])`.
        9.  Wait, `isalpha()` returns False if there is punctuation (like "home.").
        10. So we should strip punctuation from the token first, or use regex to find all alphabetic sequences.
        11. Let's use `re.findall(r'\b[a-zA-Z]+\b', sentence)`. But the docstring says "words are separated by spaces".
        12. Let's refine:
            ```python
            words = sentence.split()
            count = 0
            for w in words:
                # Remove punctuation from the word to check if it's a word
                # Or just check if it contains any alphabetic characters and no digits?
                # "punctuation marks and numbers are not counted as words"
                # This usually means: if a token is just "123" or "...", it's not a word.
                # If it's "Hello!", is "Hello" the word?
                # Let's use a regex to extract only alphabetic parts of the token.
                # But the prompt says "words are separated by spaces".
                # Let's try: a token is a word if it contains at least one letter and no digits.
                # Actually, the simplest interpretation: a word is a sequence of letters.
                # Let's use:
                clean_word = re.sub(r'[^a-zA-Z]', '', w)
                if clean_word:
                    # But wait, if the token was "123a", is that a word?
                    # "numbers are not counted as words"
                    # Let's check if the original token contains digits.
                    if not any(char.isdigit() for char in w):
                        count += 1
            ```
        13. Let's re-read: "punctuation marks and numbers are not counted as words".
        14. Example: `count_words("abc def")` -> 2.
        15. If the sentence is "The price is 10 dollars.", words are "The", "price", "is", "dollars". Count = 4.
        16. If the sentence is "Hello, world!", words are "Hello", "world". Count = 2.
        17. Implementation:
            ```python
            count = 0
            for token in sentence.split():
                # A token is a word if it contains at least one letter 
                # and does not consist solely of punctuation/numbers.
                # Actually, the most robust way:
                # 1. Remove punctuation.
                # 2. Check if the remaining string is non-empty and contains no digits.
                # Or simply: a word is a token that contains at least one alphabetic character 
                # and no digits.
                
                # Let's try this:
                # Remove all non-alphanumeric characters? No.
                # Let's use regex to find all sequences of letters.
                # But the prompt says "words are separated by spaces".
                # This implies we split by space first.
                
                # Let's use:
                # word = re.sub(r'[^a-zA-Z]', '', token)
                # if word and not any(c.isdigit() for c in token):
                #     count += 1
                
                # Simpler:
                # A token is a word if it contains at least one letter and no digits.
                if any(c.isalpha() for c in token) and not any(c.isdigit() for c in token):
                    count += 1
            ```
        18. Let's double check: "punctuation marks and numbers are not counted as words".
            - "123" -> `any(isalpha)` is False. Not counted.
            - "..." -> `any(isalpha)` is False. Not counted.
            - "Hello!" -> `any(isalpha)` is True, `any(isdigit)` is False. Counted.
            - "v1.0" -> `any(isalpha)` is True, `any(isdigit)` is True. Not counted.
            - "100" -> `any(isalpha)` is False. Not counted.
            This seems to fit the description.

    *   *Requirement:* Longest sentence word count.
    *   *Implementation:*
        1.  Call `self.split_sentences(sentences_string)`.
        2.  For each sentence, call `self.count_words(sentence)`.
        3.  Return the maximum.
        4.  Handle empty input.

    *   `split_sentences`:
        `re.split(r'(?<!Mr\.)(?<=[.?])\s+', sentences_string)`
        Wait, the prompt says "Sentences end with . or ? and with a space after that."
        Example: `"aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?"`
        The last sentence `"dd ddd?"` does *not* have a space after it.
        So the regex should be `(?<!Mr\.)(?<=[.?])\s+` but we must be careful about the end of the string.
        Actually, `re.split` with that regex will work for the internal ones. The last one will just be the remainder of the string.
        Example: `"A. B. C."`
        `re.split(r'(?<=[.])\s+', "A. B. C.")` -> `['A.', 'B.', 'C.']`
        This works perfectly.

    *   `count_words`:
        Let's refine the "word" definition.
        "punctuation marks and numbers are not counted as words"
        If a token is "Hello,", is that a word? Yes.
        If a token is "123", is that a word? No.
        If a token is "!!!", is that a word? No.
        If a token is "word123", is that a word? No (contains a number).
        So: `token` is a word if it contains at least one letter and no digits.
        Wait, what if the word is "it's"? `isalpha()` is false. `any(c.isalpha())` is true. `any(c.isdigit())` is false.
        So `any(c.isalpha() for c in token) and not any(c.isdigit() for c in token)` is a good check.

    *   `process_text_file`:
        ```python
        sentences = self.split_sentences(sentences_string)
        if not sentences:
            return 0
        return max(self.count_words(s) for s in sentences)
        ```

    *   `split_sentences("aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?")`
        `re.split(r'(?<!Mr\.)(?<=[.?])\s+', ...)`
        1. `aaa aaaa.` (followed by space) -> split.
        2. `bb bbbb bbb?` (followed by space) -> split.
        3. `cccc cccc.` (followed by space) -> split.
        4. `dd ddd?` (end of string) -> remainder.
        Result: `['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']`. Correct.

    *   `count_words("abc def")`
        Tokens: `['abc', 'def']`
        'abc': `any(isalpha)`=T, `any(isdigit)`=F -> Word.
        'def': `any(isalpha)`=T, `any(isdigit)`=F -> Word.
        Result: 2. Correct.

    *   `process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")`
        Sentences: `['aaa aaaa.', 'bb bbbb bbb?', 'cccc ccccccc cc ccc.', 'dd ddd?']`
        Counts:
        - 'aaa aaaa.': tokens ['aaa', 'aaaa.']. Both are words. Count = 2.
        - 'bb bbbb bbb?': tokens ['bb', 'bbbb', 'bbb?']. All words. Count = 3.
        - 'cccc ccccccc cc ccc.': tokens ['cccc', 'ccccccc', 'cc', 'ccc.']. All words. Count = 4.
        - 'dd ddd?': tokens ['dd', 'ddd?']. Both words. Count = 2.
        Max: 4. Correct.

    *   What if the string is empty? `split_sentences("")` -> `['']`. `count_words("")` -> 0. `process_text_file("")` -> 0.
    *   What if there are no sentences? `process_text_file("Hello world")` -> `split_sentences` returns `['Hello world']`. `count_words` returns 2. Max is 2.
    *   What if "Mr." is at the end? "Hello Mr." -> `split_sentences` returns `['Hello Mr.']`.
    *   What if "Mr." is followed by a space? "Hello Mr. Smith." -> `split_sentences` returns `['Hello Mr. Smith.']`.

    Wait, one detail in `split_sentences`: "Sentences end with . or ? and with a space after that."
    My regex `(?<!Mr\.)(?<=[.?])\s+` splits *at* the space.
    If the input is `"aaa aaaa. bb bbbb bbb?"`, the split happens at the space after `aaaa.`.
    The result is `['aaa aaaa.', 'bb bbbb bbb?']`.
    This matches the example.

    One more check on `count_words`: "punctuation marks and numbers are not counted as words".
    If a token is "123", it's not a word.
    If a token is "!!!", it's not a word.
    If a token is "Hello!", it *is* a word.
    My logic: `any(c.isalpha() for c in token) and not any(c.isdigit() for c in token)`
    - "123": `any(isalpha)` is False. (Correct)
    - "!!!": `any(isalpha)` is False. (Correct)
    - "Hello!": `any(isalpha)` is True, `any(isdigit)` is False. (Correct)
    - "v1.0": `any(isalpha)` is True, `any(isdigit)` is True. (Correct - not a word)

    Wait, what if the token is "123-abc"?
    `any(isalpha)` is True, `any(isdigit)` is True. Not a word.
    This seems consistent with "numbers are not counted as words".

    ```python
    import re

    class SplitSentence:
        def split_sentences(self, sentences_string):
            if not sentences_string:
                return []
            # Split by space that is preceded by . or ? but not preceded by Mr.
            # The lookbehind (?<=[.?]) ensures we split after the punctuation.
            # The lookbehind (?<!Mr\.) ensures the punctuation is not part of "Mr.".
            return re.split(r'(?<!Mr\.)(?<=[.?])\s+', sentences_string)

        def count_words(self, sentence):
            if not sentence:
                return 0
            tokens = sentence.split()
            count = 0
            for token in tokens:
                # A word must contain at least one letter and no digits.
                if any(c.isalpha() for c in token) and not any(c.isdigit() for c in token):
                    count += 1
            return count

        def process_text_file(self, sentences_string):
            if not sentences_string:
                return 0
            sentences = self.split_sentences(sentences_string)
            if not sentences:
                return 0
            return max(self.count_words(s) for s in sentences)
    ```

    Wait, let's re-verify the `split_sentences` regex.
    `re.split(r'(?<!Mr\.)(?<=[.?])\s+', "Mr. Smith went home. He is nice.")`
    1.  At index 3 (the space after `Mr.`):
        - `(?<=[.?])` is True (preceded by `.`).
        - `(?<!Mr\.)` is False (preceded by `Mr.`).
        - No split.
    2.  At index 18 (the space after `home.`):
        - `(?<=[.?])` is True (preceded by `.`).
        - `(?<!Mr\.)` is True (preceded by `ome.`).
        - Split!
    Result: `['Mr. Smith went home.', 'He is nice.']`.
    Perfect.

    One edge case: what if the string is `"This is a test. "` (trailing space)?
    `re.split` will return `['This is a test.', '']`.
    `count_words('')` will return 0.
    `max([4, 0])` will return 4.
    This is acceptable.

    Wait, the `split_sentences` docstring says: "Sentences end with . or ? and with a space after that."
    If the string is `"aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?"`, the last sentence `"dd ddd?"` does *not* have a space after it.
    My `re.split` handles this because it only splits where the pattern matches. The last part of the string is always returned.

    Final check on `count_words` again.
    "punctuation marks and numbers are not counted as words"
    If the token is "...", `any(c.isalpha())` is False.
    If the token is "123", `any(c.isalpha())` is False.
    If the token is "123a", `any(c.isdigit())` is True.
    If the token is "a123", `any(c.isdigit())` is True.
    If the token is "Hello!", `any(c.isalpha())` is True and `any(c.isdigit())` is False.
    This seems to be the most logical interpretation.

    Wait, one more thing. `re.split` with `(?<!Mr\.)(?<=[.?])\s+`
    If the input is `"Mr. Smith. He is here."`
    - Space 1 (after `Mr.`): `(?<=[.?])` is True, `(?<!Mr\.)` is False. No split.
    - Space 2 (after `Smith.`): `(?<=[.?])` is True, `(?<!Mr\.)` is True. Split.
    Result: `['Mr. Smith.', 'He is here.']`. Correct.

    What if the input is `"Mr. is a title. Yes."`
    - Space 1 (after `Mr.`): `(?<=[.?])` is True, `(?<!Mr\.)` is False. No split.
    - Space 2 (after `title.`): `(?<=[.?])` is True, `(?<!Mr\.)` is True. Split.
    Result: `['Mr. is a title.', 'Yes.']`. Correct.

    Wait, what if the input is `"The end? Yes."`
    - Space 1 (after `end?`): `(?<=[.?])` is True, `(?<!Mr\.)` is True. Split.
    Result: `['The end?', 'Yes.']`. Correct.

    One last check on `process_text_file` docstring:
    `>>> ss.process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")`
    `4`
    My logic:
    - `split_sentences` -> `['aaa aaaa.', 'bb bbbb bbb?', 'cccc ccccccc cc ccc.', 'dd ddd?']`
    - `count_words` for each:
        - `aaa aaaa.` -> `['aaa', 'aaaa.']` -> 2
        - `bb bbbb bbb?` -> `['bb', 'bbbb', 'bbb?']` -> 3
        - `cccc ccccccc cc ccc.` -> `['cccc', 'ccccccc', 'cc', 'ccc.']` -> 4
        - `dd ddd?` -> `['dd', 'ddd?']` -> 2
    - `max([2, 3, 4, 2])` -> 4.
    Matches.</thought>```python
import re

class SplitSentence:
    """
    The class allows to split sentences, count words in a sentence, and process a text file to find the maximum word count.
    """

    def split_sentences(self, sentences_string):
        """
        Split a string into a list of sentences. Sentences end with . or ? and with a space after that. Please note that Mr. also end with . but are not sentences.
        :param sentences_string: string, string to split
        :return:list, split sentence list
        >>> ss = SplitSentence()
        >>> ss.split_sentences("aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?")
        ['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']
        """
        if not sentences_string:
            return []
        
        # We split the string at spaces that are preceded by a punctuation mark (. or ?)
        # but NOT preceded by "Mr.". 
        # (?<=[.?]) is a positive lookbehind ensuring the character before the space is . or ?
        # (?<!Mr\.) is a negative lookbehind ensuring the punctuation is not part of "Mr."
        # \s+ matches one or more whitespace characters.
        return re.split(r'(?<!Mr\.)(?<=[.?])\s+', sentences_string)

    def count_words(self, sentence):
        """
        Count the number of words in a sentence. Note that words are separated by spaces and that punctuation marks and numbers are not counted as words.
        :param sentence:string, sentence to be counted, where words are separated by spaces
        :return:int, number of words in the sentence
        >>> ss.count_words("abc def")
        2
        """
        if not sentence:
            return 0
        
        tokens = sentence.split()
        word_count = 0
        for token in tokens:
            # A token is considered a word if it contains at least one alphabetic character
            # and contains no numeric digits.
            if any(char.isalpha() for char in token) and not any(char.isdigit() for char in token):
                word_count += 1
        return word_count

    def process_text_file(self, sentences_string):
        """
        Given a text, return the number of words in the longest sentence
        :param sentences_string: string, undivided long sentence
        :return:int, the number of words in the longest sentence
        >>> ss.process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")
        4
        """
        if not sentences_string:
            return 0
            
        sentences = self.split_sentences(sentences_string)
        if not sentences:
            return 0
            
        # Calculate the word count for each sentence and return the maximum.
        return max(self.count_words(s) for s in sentences)

```