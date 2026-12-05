<thought>*   Goal: Implement a Python class `Lemmatization` with three methods: `lemmatize_sentence`, `get_pos_tag`, and `remove_punctuation`.
    *   Dependencies: `nltk`, `WordNetLemmatizer`, `pos_tag`, `word_tokenize`, `string`.
    *   Specific requirements:
        *   `__init__`: Initialize `WordNetLemmatizer`.
        *   `remove_punctuation`: Remove punctuation from a string.
        *   `get_pos_tag`: Remove punctuation, tokenize, and return POS tags.
        *   `lemmatize_sentence`: Remove punctuation, tokenize, get POS tags, and lemmatize based on those tags.

    *   `remove_punctuation(sentence)`:
        *   Input: `sentence` (str).
        *   Output: `sentence` without punctuation (str).
        *   Implementation: Use `string.punctuation` and a translation table or a list comprehension. `sentence.translate(str.maketrans('', '', string.punctuation))` is efficient.

    *   `get_pos_tag(sentence)`:
        *   Input: `sentence` (str).
        *   Output: List of POS tags.
        *   Steps:
            1.  Call `self.remove_punctuation(sentence)`.
            2.  Tokenize using `word_tokenize`.
            3.  Get POS tags using `pos_tag`.
            4.  Extract only the tags (the second element of each tuple).

    *   `lemmatize_sentence(sentence)`:
        *   Input: `sentence` (str).
        *   Output: List of lemmatized words.
        *   Steps:
            1.  Call `self.remove_punctuation(sentence)`.
            2.  Tokenize using `word_tokenize`.
            3.  Get POS tags using `pos_tag`.
            4.  Map NLTK POS tags to WordNet POS tags (since `WordNetLemmatizer.lemmatize` expects WordNet tags like 'v', 'n', 'a', 'r').
                *   `J` -> `wordnet.ADJ`
                *   `V` -> `wordnet.VERB`
                *   `N` -> `wordnet.NOUN`
                *   `R` -> `wordnet.ADV`
                *   Default -> `wordnet.NOUN`
            5.  Lemmatize each word using the mapped tag.

    *   NLTK's `pos_tag` returns tags like 'VBG', 'NN', etc.
    *   `WordNetLemmatizer.lemmatize(word, pos=...)` expects:
        *   `wordnet.NOUN` ('n')
        *   `wordnet.VERB` ('v')
        *   `wordnet.ADJ` ('a')
        *   `wordnet.ADV` ('r')
    *   Mapping logic:
        ```python
        from nltk.corpus import wordnet
        def get_wordnet_pos(treebank_tag):
            if treebank_tag.startswith('J'):
                return wordnet.ADJ
            elif treebank_tag.startswith('V'):
                return wordnet.VERB
            elif treebank_tag.startswith('N'):
                return wordnet.NOUN
            elif treebank_tag.startswith('R'):
                return wordnet.ADV
            else:
                return wordnet.NOUN
        ```

    *   `lemmatize_sentence("I am running in a race.")` -> `['I', 'be', 'run', 'in', 'a', 'race']`
    *   `get_pos_tag("I am running in a race.")` -> `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`
    *   `remove_punctuation("I am running in a race.")` -> `'I am running in a race'`

    *Wait*, looking at the `get_pos_tag` example: `['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']`.
    Let's check `pos_tag(word_tokenize("I am running in a race"))`:
    - I: PRP
    - am: VBP
    - running: VBG
    - in: IN
    - a: DT
    - race: NN
    This matches.

    Now `lemmatize_sentence`:
    - I (PRP) -> I
    - am (VBP) -> be
    - running (VBG) -> run
    - in (IN) -> in
    - a (DT) -> a
    - race (NN) -> race
    This matches the example `['I', 'be', 'run', 'in', 'a', 'race']`.

    *   Imports: `nltk`, `WordNetLemmatizer`, `pos_tag`, `word_tokenize`, `string`.
    *   Need `from nltk.corpus import wordnet` for the mapping.
    *   Ensure `nltk.download` calls are present as requested.

    *   `remove_punctuation`: `sentence.translate(str.maketrans('', '', string.punctuation))`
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
        
        from nltk.corpus import wordnet
        def get_wordnet_pos(tag):
            if tag.startswith('J'): return wordnet.ADJ
            elif tag.startswith('V'): return wordnet.VERB
            elif tag.startswith('N'): return wordnet.NOUN
            elif tag.startswith('R'): return wordnet.ADV
            else: return wordnet.NOUN
            
        return [self.lemmatizer.lemmatize(word, get_wordnet_pos(tag)) for word, tag in tags]
        ```

    *   Class name: `Lemmatization` (Correct)
    *   Method names: `__init__`, `lemmatize_sentence`, `get_pos_tag`, `remove_punctuation` (Correct)
    *   Signatures: Unchanged (Correct)
    *   Docstrings: Kept (Correct)
    *   Imports: Included (Correct)

    *Self-Correction on `remove_punctuation`*: The example shows "I am running in a race." -> "I am running in a race". The period is removed. `string.punctuation` contains `!"#$%&'()*+,-./:;<=>?@[\]^_{|}~`. This works.

    *Self-Correction on `nltk.download`*: The prompt provides the download lines. I should include them.

    *Wait*, the prompt asks for the complete Python code of the class. I should make sure `wordnet` is imported inside the method or at the top. Since I can't change the provided import block at the top (the prompt says "keep the class name, method names and signatures unchanged", but it doesn't explicitly forbid adding imports at the top, though it provides a starting block). I'll add `from nltk.corpus import wordnet` to the top for cleanliness.

    Let's double check the `lemmatize_sentence` logic.
    `I` (PRP) -> `get_wordnet_pos('PRP')` -> `wordnet.NOUN` -> `lemmatizer.lemmatize('I', 'n')` -> `'I'`.
    `am` (VBP) -> `get_wordnet_pos('VBP')` -> `wordnet.VERB` -> `lemmatizer.lemmatize('am', 'v')` -> `'be'`.
    `running` (VBG) -> `get_wordnet_pos('VBG')` -> `wordnet.VERB` -> `lemmatizer.lemmatize('running', 'v')` -> `'run'`.
    This aligns perfectly with the example.</thought>```python
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
from nltk.corpus import wordnet
import string

nltk.download('averaged_perceptron_tagger')
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

class Lemmatization:
    """
    This is a class about Lemmatization, which utilizes the nltk library to perform lemmatization and part-of-speech tagging on sentences, as well as remove punctuation.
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
        pos_tags = pos_tag(tokens)
        
        # Helper function to map NLTK POS tags to WordNet POS tags
        def get_wordnet_pos(treebank_tag):
            if treebank_tag.startswith('J'):
                return wordnet.ADJ
            elif treebank_tag.startswith('V'):
                return wordnet.VERB
            elif treebank_tag.startswith('N'):
                return wordnet.NOUN
            elif treebank_tag.startswith('R'):
                return wordnet.ADV
            else:
                return wordnet.NOUN

        # Lemmatize each word based on its mapped POS tag
        lemmatized_words = [self.lemmatizer.lemmatize(word, get_wordnet_pos(tag)) for word, tag in pos_tags]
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
        # Remove punctuation and tokenize
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        
        # Get POS tags
        pos_tags = pos_tag(tokens)
        
        # Return only the tags
        return [tag for word, tag in pos_tags]

    def remove_punctuation(self, sentence):
        """
        Removes punctuation from the input text.
        :param sentence: a sentence str
        :return: str, sentence without any punctuation
        >>> lemmatization = Lemmatization()
        >>> lemmatization.remove_punctuation("I am running in a race.")
        'I am running in a race'

        """
        # Create a translation table that maps every punctuation character to None
        return sentence.translate(str.maketrans('', '', string.punctuation))
```