<thought>*   Class: `Lemmatization`
    *   Methods: `__init__`, `lemmatize_sentence`, `get_pos_tag`, `remove_punctuation`.
    *   Dependencies: `nltk`, `WordNetLemmatizer`, `pos_tag`, `word_tokenize`, `wordnet`, `string`.
    *   Functionality:
        *   `remove_punctuation`: Removes punctuation using `str.translate`.
        *   `get_pos_tag`: Removes punctuation $\rightarrow$ tokenizes $\rightarrow$ tags $\rightarrow$ returns tags.
        *   `lemmatize_sentence`: Removes punctuation $\rightarrow$ tokenizes $\rightarrow$ tags $\rightarrow$ maps tags to WordNet tags $\rightarrow$ lemmatizes $\rightarrow$ returns words.

    *   *Duplication:* Both `lemmatize_sentence` and `get_pos_tag` repeat the logic: `remove_punctuation` $\rightarrow$ `word_tokenize` $\rightarrow$ `pos_tag`.
    *   *Complexity/Readability:* `get_wordnet_pos` is defined inside `lemmatize_sentence`. It should be a separate helper method or a mapping dictionary to improve readability and potentially reuse.
    *   *Performance/Design:* `nltk.download` calls are at the top level. While common in scripts, in a library/class context, they might be better handled or kept as is if the environment requires them. However, the prompt asks to refactor the class.
    *   *Code Smell:* The `get_wordnet_pos` logic is a series of `if/elif` which can be simplified using a dictionary or a more concise mapping.

    *   Create a private helper method `_preprocess_and_tag` to handle the common logic of punctuation removal, tokenization, and POS tagging.
    *   Move `get_wordnet_pos` to a private method or use a mapping dictionary.
    *   Ensure all public method signatures and return values remain identical.

    *   *Mapping Dictionary:*
        ```python
        TAG_MAP = {
            'J': wordnet.ADJ,
            'V': wordnet.VERB,
            'N': wordnet.NOUN,
            'R': wordnet.ADV
        }
        ```
    *   *Helper Method:*
        ```python
        def _get_tokens_and_tags(self, sentence):
            clean_sentence = self.remove_punctuation(sentence)
            tokens = word_tokenize(clean_sentence)
            return pos_tag(tokens)
        ```

    *   `lemmatize_sentence(self, sentence)`:
        1. Call `_get_tokens_and_tags`.
        2. Map tags using `_get_wordnet_pos`.
        3. Lemmatize.
    *   `get_pos_tag(self, sentence)`:
        1. Call `_get_tokens_and_tags`.
        2. Return tags.
    *   `remove_punctuation(self, sentence)`: Keep as is (it's efficient).

    *   Class name: `Lemmatization` (Check)
    *   Public methods: `lemmatize_sentence`, `get_pos_tag`, `remove_punctuation` (Check)
    *   Signatures: `(self, sentence)` (Check)
    *   Return values: List of lemmatized words, List of tags, String without punctuation (Check)

    *   Imports: Keep them.
    *   Downloads: Keep them (as they are necessary for the code to run).
    *   Docstrings: Keep them (they are part of the original behavior/documentation).</thought>```python
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
from nltk.corpus import wordnet
import string

# Ensure necessary NLTK resources are downloaded
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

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
        pos_tags = self._get_tokens_and_tags(sentence)
        return [
            self.lemmatizer.lemmatize(word, self._get_wordnet_pos(tag)) 
            for word, tag in pos_tags
        ]

    def get_pos_tag(self, sentence):
        """
        Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word.
        :param sentence: a sentence str
        :return: list, part of speech tag of each word in the sentence.
        >>> lemmatization = Lemmatization()
        >>> lemmatization.get_pos_tag("I am running in a race.")
        ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']
        """
        pos_tags = self._get_tokens_and_tags(sentence)
        return [tag for _, tag in pos_tags]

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

    def _get_tokens_and_tags(self, sentence):
        """
        Internal helper to handle the common pipeline of cleaning, tokenizing, and tagging.
        """
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        return pos_tag(tokens)

    def _get_wordnet_pos(self, treebank_tag):
        """
        Internal helper to map NLTK Treebank POS tags to WordNet POS tags.
        """
        tag_map = {
            'J': wordnet.ADJ,
            'V': wordnet.VERB,
            'N': wordnet.NOUN,
            'R': wordnet.ADV
        }
        # Return the mapped tag based on the first character of the Treebank tag, 
        # defaulting to NOUN if no match is found.
        return tag_map.get(treebank_tag[0], wordnet.NOUN)
```