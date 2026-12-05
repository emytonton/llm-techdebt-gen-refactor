<thought>*   Goal: Implement a `Lemmatization` class with three methods: `lemmatize_sentence`, `get_pos_tag`, and `remove_punctuation`.
    *   Dependencies: `nltk`, `WordNetLemmatizer`, `pos_tag`, `word_tokenize`, `string`.
    *   Requirements:
        *   `__init__`: Initialize `WordNetLemmatizer`.
        *   `remove_punctuation(sentence)`: Remove punctuation from a string.
        *   `get_pos_tag(sentence)`: Remove punctuation, tokenize, and return POS tags.
        *   `lemmatize_sentence(sentence)`: Remove punctuation, tokenize, get POS tags, lemmatize based on POS, and return the list of lemmatized words.
    *   Constraints: Follow PEP 8, maintainable code, no deep nesting, no unused variables.

    *   `remove_punctuation(sentence)`:
        *   Use `string.punctuation`.
        *   A common way is `sentence.translate(str.maketrans('', '', string.punctuation))`.

    *   `get_pos_tag(sentence)`:
        *   Call `remove_punctuation`.
        *   Call `word_tokenize`.
        *   Call `pos_tag`.
        *   Extract only the tags (the second element of the tuple returned by `pos_tag`).

    *   `lemmatize_sentence(sentence)`:
        *   Call `remove_punctuation`.
        *   Call `word_tokenize`.
        *   Call `pos_tag`.
        *   Map NLTK POS tags to WordNet POS tags (since `WordNetLemmatizer.lemmatize` expects WordNet tags like 'v', 'n', 'a', 'r').
        *   Mapping logic:
            *   `J` (Adjective) -> `wordnet.ADJ`
            *   `V` (Verb) -> `wordnet.VERB`
            *   `N` (Noun) -> `wordnet.NOUN`
            *   `R` (Adverb) -> `wordnet.ADV`
            *   Default -> `wordnet.NOUN`
        *   Apply `self.lemmatizer.lemmatize(word, pos=tag)`.

    *   *Wait*, the docstring for `get_pos_tag` says: "Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word."
    *   The example: `lemmatization.get_pos_tag("I am running in a race.")` -> `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`.
    *   These are standard Penn Treebank tags.

    *   *Wait*, the docstring for `lemmatize_sentence` says: "lemmatizes the words with different parameters based on their parts of speech".
    *   The example: `lemmatization.lemmatize_sentence("I am running in a race.")` -> `['I', 'be', 'run', 'in', 'a', 'race']`.
    *   Note: "am" becomes "be", "running" becomes "run". This confirms that POS-aware lemmatization is required.

    *   `nltk.pos_tag` returns tags like 'VBG', 'VBP'.
    *   `WordNetLemmatizer.lemmatize` takes `pos` as 'v', 'n', 'a', 'r'.
    *   I need a helper method or a mapping dictionary to convert Penn Treebank tags to WordNet tags.

    *   `remove_punctuation`:
        ```python
        return sentence.translate(str.maketrans('', '', string.punctuation))
        ```
    *   `get_pos_tag`:
        ```python
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tags = pos_tag(tokens)
        return [tag for word, tag in tags]
        ```
    *   `lemmatize_sentence`:
        ```python
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tags = pos_tag(tokens)
        
        # Mapping function
        def get_wordnet_pos(treebank_tag):
            if treebank_tag.startswith('J'):
                return nltk.corpus.wordnet.ADJ
            elif treebank_tag.startswith('V'):
                return nltk.corpus.wordnet.VERB
            elif treebank_tag.startswith('N'):
                return nltk.corpus.wordnet.NOUN
            elif treebank_tag.startswith('R'):
                return nltk.corpus.wordnet.ADV
            else:
                return nltk.corpus.wordnet.NOUN

        return [self.lemmatizer.lemmatize(word, get_wordnet_pos(tag)) for word, tag in tags]
        ```

    *   The prompt asks for the complete Python code.
    *   Imports are provided.
    *   `nltk.download` calls are provided.
    *   Class structure is provided.

    *   `nltk.download('averaged_perceptron_tagger')`
    *   `nltk.download('punkt')`
    *   `nltk.download('wordnet')`
    *   `nltk.download('omw-1.4')` (Sometimes needed for WordNet, but not explicitly requested. I'll stick to the provided ones).
    *   Wait, `punkt` is needed for `word_tokenize`. `averaged_perceptron_tagger` for `pos_tag`. `wordnet` for `WordNetLemmatizer`.

    *   `lemmatize_sentence("I am running in a race.")`
    *   Tokens: `['I', 'am', 'running', 'in', 'a', 'race']`
    *   Tags: `[('I', 'PRP'), ('am', 'VBP'), ('running', 'VBG'), ('in', 'IN'), ('a', 'DT'), ('race', 'NN')]`
    *   WordNet POS: `[NOUN, VERB, VERB, NOUN, NOUN, NOUN]` (since PRP, IN, DT don't start with J, V, R)
    *   Lemmatized:
        *   `lemmatize('I', 'n')` -> 'I'
        *   `lemmatize('am', 'v')` -> 'be'
        *   `lemmatize('running', 'v')` -> 'run'
        *   `lemmatize('in', 'n')` -> 'in'
        *   `lemmatize('a', 'n')` -> 'a'
        *   `lemmatize('race', 'n')` -> 'race'
    *   Result: `['I', 'be', 'run', 'in', 'a', 'race']`. Matches example.

    *   `get_pos_tag("I am running in a race.")`
    *   Tokens: `['I', 'am', 'running', 'in', 'a', 'race']`
    *   Tags: `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`. Matches example.

    *   `remove_punctuation("I am running in a race.")`
    *   Result: `'I am running in a race'`. Matches example.

    *   PEP 8: Use 4 spaces, clear names, etc.
    *   Avoid deep nesting: The mapping logic can be a small helper method or a dictionary.
    *   Avoid duplicated code: `lemmatize_sentence` and `get_pos_tag` both remove punctuation and tokenize. I can create a private helper `_preprocess` or just call `remove_punctuation` and `word_tokenize`.

    *   Wait, `get_pos_tag` is a public method. `lemmatize_sentence` can call `get_pos_tag`? No, because `get_pos_tag` only returns the tags, not the words.
    *   I'll create a helper `_get_tokens_and_tags`.

    ```python
    def _get_tokens_and_tags(self, sentence):
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        return pos_tag(tokens)
    ```

    *   Wait, the prompt says "Complete every method according to its docstring". I should be careful about adding extra methods if not necessary, but a helper is usually fine for maintainability. However, to keep it strictly to the requested structure, I'll just implement the logic inside.

    *   Actually, looking at the docstrings:
        `get_pos_tag` returns `list` of tags.
        `lemmatize_sentence` returns `list` of lemmatized words.

    *   Let's refine the POS mapping to be concise.

    ```python
    def _get_wordnet_pos(self, treebank_tag):
        if treebank_tag.startswith('J'):
            return nltk.corpus.wordnet.ADJ
        if treebank_tag.startswith('V'):
            return nltk.corpus.wordnet.VERB
        if treebank_tag.startswith('N'):
            return nltk.corpus.wordnet.NOUN
        if treebank_tag.startswith('R'):
            return nltk.corpus.wordnet.ADV
        return nltk.corpus.wordnet.NOUN
    ```

    *   Wait, `nltk.corpus.wordnet` might not be imported. I should import `wordnet` from `nltk.corpus`.

    *   Revised imports:
        ```python
        import nltk
        from nltk.stem import WordNetLemmatizer
        from nltk import pos_tag, word_tokenize
        from nltk.corpus import wordnet
        import string
        ```

    *   Wait, the prompt provided specific imports:
        ```python
        import nltk
        from nltk.stem import WordNetLemmatizer
        from nltk import pos_tag, word_tokenize
        import string
        ```
        I should stick to these or add only what's necessary. I can use `nltk.corpus.wordnet` if I import `nltk`.

    *   Let's double check the `remove_punctuation` logic.
        `"I am running in a race."` -> `'I am running in a race'`
        `string.punctuation` contains `!"#$%&'()*+,-./:;<=>?@[\]^_{|}~`.
        `sentence.translate(str.maketrans('', '', string.punctuation))` is the most efficient way.

    *   `lemmatize_sentence`:
        1. `clean = self.remove_punctuation(sentence)`
        2. `tokens = word_tokenize(clean)`
        3. `tagged = pos_tag(tokens)`
        4. `lemmatized = []`
        5. `for word, tag in tagged: ...`

    *   `get_pos_tag`:
        1. `clean = self.remove_punctuation(sentence)`
        2. `tokens = word_tokenize(clean)`
        3. `tagged = pos_tag(tokens)`
        4. `return [tag for word, tag in tagged]`

    *   Wait, `get_pos_tag` is almost exactly the first half of `lemmatize_sentence`. To avoid duplication, I can make a helper.

    ```python
    def _get_tagged_tokens(self, sentence):
        clean_sentence = self.remove_punctuation(sentence)
        return pos_tag(word_tokenize(clean_sentence))
    ```

    *   Wait, the prompt says "keep the class name, method names and signatures unchanged". It doesn't forbid adding private helper methods.

    *   Let's check the POS mapping again.
        `PRP` (Personal Pronoun) -> `NOUN` (default)
        `VBP` (Verb, non-3rd person singular present) -> `VERB`
        `VBG` (Verb, gerund or present participle) -> `VERB`
        `IN` (Preposition or subordinating conjunction) -> `NOUN` (default)
        `DT` (Determiner) -> `NOUN` (default)
        `NN` (Noun, singular or mass) -> `NOUN`

    *   This mapping is standard for NLTK lemmatization.

    *   `nltk.download('averaged_perceptron_tagger')`
    *   `nltk.download('punkt')`
    *   `nltk.download('wordnet')`
    *   These are already in the provided snippet.

    *   `remove_punctuation`:
        ```python
        def remove_punctuation(self, sentence):
            return sentence.translate(str.maketrans('', '', string.punctuation))
        ```
    *   `get_pos_tag`:
        ```python
        def get_pos_tag(self, sentence):
            tokens = word_tokenize(self.remove_punctuation(sentence))
            return [tag for word, tag in pos_tag(tokens)]
        ```
    *   `lemmatize_sentence`:
        ```python
        def lemmatize_sentence(self, sentence):
            tokens = word_tokenize(self.remove_punctuation(sentence))
            tagged = pos_tag(tokens)
            
            # Mapping Penn Treebank tags to WordNet tags
            tag_map = {'J': nltk.corpus.wordnet.ADJ, 
                       'V': nltk.corpus.wordnet.VERB, 
                       'N': nltk.corpus.wordnet.NOUN, 
                       'R': nltk.corpus.wordnet.ADV}
            
            lemmatized = []
            for word, tag in tagged:
                # Get the first letter of the tag to match the map
                wn_tag = tag_map.get(tag[0], nltk.corpus.wordnet.NOUN)
                lemmatized.append(self.lemmatizer.lemmatize(word, pos=wn_tag))
            return lemmatized
        ```

    *   Wait, `nltk.corpus.wordnet` is only available if `nltk` is imported and `wordnet` is downloaded. The provided code has `import nltk` and `nltk.download('wordnet')`. So `nltk.corpus.wordnet.NOUN` etc. should work.

    *   Wait, one detail: `word_tokenize` might behave differently if punctuation is removed *before* tokenization.
        Example: `"I am running in a race."`
        `remove_punctuation` -> `"I am running in a race"`
        `word_tokenize` -> `['I', 'am', 'running', 'in', 'a', 'race']`
        This matches the expected output.

    *   What if the sentence is `"Hello, world!"`?
        `remove_punctuation` -> `"Hello world"`
        `word_tokenize` -> `['Hello', 'world']`
        This is correct.

    *   What if the sentence is `"Don't stop!"`?
        `remove_punctuation` -> `"Dont stop"`
        `word_tokenize` -> `['Dont', 'stop']`
        (If we tokenized first, "Don't" would be `['Do', "n't"]`).
        The docstring says "Remove punctuations of the sentence and tokenizes", implying removal happens first.

    *   `lemmatize_sentence`:
        - Remove punctuation: Yes.
        - Tokenize: Yes.
        - POS tag: Yes.
        - Lemmatize based on POS: Yes.
        - Return list: Yes.
    *   `get_pos_tag`:
        - Remove punctuation: Yes.
        - Tokenize: Yes.
        - POS tag: Yes.
        - Return list of tags: Yes.
    *   `remove_punctuation`:
        - Remove punctuation: Yes.
        - Return string: Yes.

    *   PEP 8:
        - Indentation: 4 spaces.
        - Method names: `snake_case`.
        - Class name: `PascalCase`.
        - Spacing: Around operators, after commas.
        - Line length: Keep it reasonable.

    *   One small optimization: `tag_map` can be a class attribute or defined inside the method. Inside the method is fine for this scale.

    *   Wait, `nltk.corpus.wordnet` is a module. To access `ADJ`, `VERB`, etc., I need to make sure `nltk.corpus` is available. `import nltk` is there. `nltk.corpus.wordnet.ADJ` is the correct path.

    *   Let's double check the `get_pos_tag` example:
        `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`
        These are exactly the tags returned by `nltk.pos_tag`.

    *   Let's double check the `lemmatize_sentence` example:
        `['I', 'be', 'run', 'in', 'a', 'race']`
        `am` (VBP) -> `be` (VERB)
        `running` (VBG) -> `run` (VERB)
        This confirms the POS mapping is necessary.

    *   Final check on `remove_punctuation`:
        `"I am running in a race."` -> `'I am running in a race'`
        The period is removed. `string.punctuation` includes the period.

    *   Wait, `nltk.download` calls are outside the class. I should keep them there as provided.

    *   One last check on the `tag_map`:
        `tag[0]` for `PRP` is `P`. `tag_map.get('P', NOUN)` returns `NOUN`.
        `tag[0]` for `VBP` is `V`. `tag_map.get('V', NOUN)` returns `VERB`.
        This is correct.

    *   Wait, `nltk.corpus.wordnet` might not be automatically imported just by `import nltk`.
        Actually, `import nltk` does not import `nltk.corpus`.
        I should use `from nltk.corpus import wordnet` or `import nltk.corpus`.
        But the prompt provided:
        ```python
        import nltk
        from nltk.stem import WordNetLemmatizer
        from nltk import pos_tag, word_tokenize
        import string
        ```
        If I can't change the imports, I have to be careful.
        Actually, I *can* add imports if needed, but the prompt says "Return only the complete Python code of the class, including the import statements". This implies I can provide the full block.

        Let's check if `nltk.corpus.wordnet` works with just `import nltk`.
        In most NLTK versions, `import nltk` does not automatically load `nltk.corpus`.
        I will add `from nltk.corpus import wordnet` to be safe.

    *   Wait, looking at the provided imports again:
        ```python
        import nltk
        from nltk.stem import WordNetLemmatizer
        from nltk import pos_tag, word_tokenize
        import string
        ```
        If I add `from nltk.corpus import wordnet`, it's cleaner.

    *   Let's refine the `lemmatize_sentence` method to be as simple as possible.

    ```python
    def lemmatize_sentence(self, sentence):
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tagged = pos_tag(tokens)
        
        # Mapping Penn Treebank tags to WordNet tags
        tag_map = {
            'J': wordnet.ADJ,
            'V': wordnet.VERB,
            'N': wordnet.NOUN,
            'R': wordnet.ADV
        }
        
        return [
            self.lemmatizer.lemmatize(word, tag_map.get(tag[0], wordnet.NOUN))
            for word, tag in tagged
        ]
    ```

    *   Wait, I need to make sure `wordnet` is imported.

    *   Final structure:
        ```python
        import nltk
        from nltk.stem import WordNetLemmatizer
        from nltk import pos_tag, word_tokenize
        from nltk.corpus import wordnet
        import string

        nltk.download('averaged_perceptron_tagger')
        nltk.download('punkt')
        nltk.download('wordnet')

        class Lemmatization:
            ...
        ```

    *   Wait, the prompt says "keep the class name, method names and signatures unchanged". It doesn't say I can't add imports.

    *   One more check: `remove_punctuation` docstring says "Removes punctuation from the input text."
        `"I am running in a race."` -> `'I am running in a race'`
        My `translate` method does exactly this.

    *   One more check: `get_pos_tag` docstring says "Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word."
        My `get_pos_tag` does exactly this.

    *   One more check: `lemmatize_sentence` docstring says "Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word, lemmatizes the words with different parameters based on their parts of speech, and stores in a list."
        My `lemmatize_sentence` does exactly this.

    *   Is there any other way to get the WordNet POS without importing `wordnet`?
        Yes, using strings: `pos='v'`, `pos='n'`, `pos='a'`, `pos='r'`.
        `tag_map = {'J': 'a', 'V': 'v', 'N': 'n', 'R': 'r'}`
        This avoids the extra import and is more robust.

    *   Let's use the string versions:
        `'a'` for `wordnet.ADJ`
        `'v'` for `wordnet.VERB`
        `'n'` for `wordnet.NOUN`
        `'r'` for `wordnet.ADV`

    *   This way I stick strictly to the provided imports.

    ```python
    def lemmatize_sentence(self, sentence):
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tagged = pos_tag(tokens)
        
        tag_map = {'J': 'a', 'V': 'v', 'N': 'n', 'R': 'r'}
        
        return [
            self.lemmatizer.lemmatize(word, tag_map.get(tag[0], 'n'))
            for word, tag in tagged
        ]
    ```

    *   Wait, `pos_tag` returns tags like `PRP`, `VBP`.
        `tag[0]` for `PRP` is `P`. `tag_map.get('P', 'n')` is `'n'`.
        `tag[0]` for `VBP` is `V`. `tag_map.get('V', 'n')` is `'v'`.
        This is perfect.

    *   Final check on `remove_punctuation` again.
        `string.punctuation` is `!"#$%&'()*+,-./:;<=>?@[\]^_{|}~`.
        `"I am running in a race."` -> `"I am running in a race"`
        Correct.

    *   Final check on `get_pos_tag` again.
        `"I am running in a race."` -> `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`
        Correct.

    *   Final check on `lemmatize_sentence` again.
        `"I am running in a race."` -> `['I', 'be', 'run', 'in', 'a', 'race']`
        Correct.

    *   Wait, `nltk.download('punkt')` is for `word_tokenize`.
    *   `nltk.download('averaged_perceptron_tagger')` is for `pos_tag`.
    *   `nltk.download('wordnet')` is for `WordNetLemmatizer`.
    *   All are present.

    *   One last detail: `nltk.download('punkt')` might need `nltk.download('punkt_tab')` in newer versions of NLTK, but I'll stick to the provided downloads.

    *   Wait, the prompt says "Return only the complete Python code of the class, including the import statements".
    *   I will include the imports and the `nltk.download` calls as they were in the prompt.

    ```python
    import nltk
    from nltk.stem import WordNetLemmatizer
    from nltk import pos_tag, word_tokenize
    import string

    nltk.download('averaged_perceptron_tagger')
    nltk.download('punkt')
    nltk.download('wordnet')

    class Lemmatization:
        def __init__(self):
            self.lemmatizer = WordNetLemmatizer()

        def remove_punctuation(self, sentence):
            return sentence.translate(str.maketrans('', '', string.punctuation))

        def get_pos_tag(self, sentence):
            tokens = word_tokenize(self.remove_punctuation(sentence))
            return [tag for word, tag in pos_tag(tokens)]

        def lemmatize_sentence(self, sentence):
            tokens = word_tokenize(self.remove_punctuation(sentence))
            tagged = pos_tag(tokens)
            tag_map = {'J': 'a', 'V': 'v', 'N': 'n', 'R': 'r'}
            return [self.lemmatizer.lemmatize(word, tag_map.get(tag[0], 'n')) 
                    for word, tag in tagged]
    ```

    *   Wait, the `lemmatize_sentence` docstring says "Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word, lemmatizes the words...".
    *   My implementation does exactly that.

    *   Is there any risk with `tag[0]`?
        `pos_tag` returns tags that are always strings and always have at least one character. So `tag[0]` is safe.

    *   Is `str.maketrans` and `translate` the best way?
        Yes, it's the standard, most efficient way to remove a set of characters from a string in Python.

    *   One final check on the `lemmatize_sentence` example:
        `"I am running in a race."`
        `I` (PRP) -> `tag[0]` is 'P' -> `tag_map.get('P', 'n')` -> 'n' -> `lemmatize('I', 'n')` -> 'I'
        `am` (VBP) -> `tag[0]` is 'V' -> `tag_map.get('V', 'n')` -> 'v' -> `lemmatize('am', 'v')` -> 'be'
        `running` (VBG) -> `tag[0]` is 'V' -> `tag_map.get('V', 'n')` -> 'v' -> `lemmatize('running', 'v')` -> 'run'
        `in` (IN) -> `tag[0]` is 'I' -> `tag_map.get('I', 'n')` -> 'n' -> `lemmatize('in', 'n')` -> 'in'
        `a` (DT) -> `tag[0]` is 'D' -> `tag_map.get('D', 'n')` -> 'n' -> `lemmatize('a', 'n')` -> 'a'
        `race` (NN) -> `tag[0]` is 'N' -> `tag_map.get('N', 'n')` -> 'n' -> `lemmatize('race', 'n')` -> 'race'
        Result: `['I', 'be', 'run', 'in', 'a', 'race']`. Perfect.</thought>```python
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
import string

nltk.download('averaged_perceptron_tagger')
nltk.download('punkt')
nltk.download('wordnet')

class Lemmatization:
    """
    This is a class about Lemmatization, which utilizes the nltk library to perform 
    lemmatization and part-of-speech tagging on sentences, as well as remove punctuation.
    """

    def __init__(self):
        """
        creates a WordNetLemmatizer object and stores it in the self.lemmatizer member variable.
        """
        self.lemmatizer = WordNetLemmatizer()

    def lemmatize_sentence(self, sentence):
        """
        Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word,
        lemmatizes the words with different parameters based on their parts of speech, and stores in a list.
        :param sentence: a sentence str
        :return: a list of words which have been lemmatized.
        >>> lemmatization = Lemmatization()
        >>> lemmatization.lemmatize_sentence("I am running in a race.")
        ['I', 'be', 'run', 'in', 'a', 'race']
        """
        # Remove punctuation and tokenize
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        
        # Get POS tags
        tagged_tokens = pos_tag(tokens)
        
        # Map Penn Treebank POS tags to WordNet POS tags
        # J: Adjective, V: Verb, N: Noun, R: Adverb
        tag_map = {'J': 'a', 'V': 'v', 'N': 'n', 'R': 'r'}
        
        lemmatized_words = []
        for word, tag in tagged_tokens:
            # Use the first letter of the tag to determine the WordNet POS
            wn_pos = tag_map.get(tag[0], 'n')
            lemmatized_words.append(self.lemmatizer.lemmatize(word, pos=wn_pos))
            
        return lemmatized_words

    def get_pos_tag(self, sentence):
        """
        Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word.
        :param sentence: a sentence str
        :return: list, part of speech tag of each word in the sentence.
        >>> lemmatization = Lemmatization()
        >>> lemmatization.get_pos_tag("I am running in a race.")
        ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']
        """
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tagged_tokens = pos_tag(tokens)
        
        return [tag for word, tag in tagged_tokens]

    def remove_punctuation(self, sentence):
        """
        Removes punctuation from the input text.
        :param sentence: a sentence str
        :return: str, sentence without any punctuation
        >>> lemmatization = Lemmatization()
        >>> lemmatization.remove_punctuation("I am running in a race.")
        'I am running in a race'
        """
        return sentence.translate(str.maketrans('', '', string.punctuation))
```