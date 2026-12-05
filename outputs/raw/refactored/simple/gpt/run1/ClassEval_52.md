```python
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
import string


# Download required NLTK data (idempotent, safe to call multiple times)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)


class Lemmatization:
    """
    This is a class about Lemmatization, which utilizes the nltk library to perform lemmatization and part-of-speech tagging on sentences, as well as remove punctuation.
    """

    # Pre-computed translation table for punctuation removal
    _PUNCTUATION_TRANSLATOR = str.maketrans('', '', string.punctuation)

    # Mapping from Penn Treebank tag prefixes to WordNet POS tags
    _WORDNET_POS_MAP = {
        'J': 'a',  # adjective
        'V': 'v',  # verb
        'N': 'n',  # noun
        'R': 'r',  # adverb
    }

    def __init__(self):
        """
        Creates a WordNetLemmatizer object and stores it in the self.lemmatizer member variable.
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
        tagged_tokens = self._preprocess(sentence)
        lemmatized = []
        for word, tag in tagged_tokens:
            wn_pos = self._get_wordnet_pos(tag)
            lemma = self.lemmatizer.lemmatize(word, pos=wn_pos) if wn_pos else self.lemmatizer.lemmatize(word)
            lemmatized.append(lemma)
        return lemmatized

    def get_pos_tag(self, sentence):
        """
        Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word.
        :param sentence: a sentence str
        :return: list, part of speech tag of each word in the sentence.
        >>> lemmatization = Lemmatization()
        >>> lemmatization.get_pos_tag("I am running in a race.")
        ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']

        """
        tagged_tokens = self._preprocess(sentence)
        return [tag for _, tag in tagged_tokens]

    def remove_punctuation(self, sentence):
        """
        Removes punctuation from the input text.
        :param sentence: a sentence str
        :return: str, sentence without any punctuation
        >>> lemmatization = Lemmatization()
        >>> lemmatization.remove_punctuation("I am running in a race.")
        'I am running in a race'

        """
        return sentence.translate(self._PUNCTUATION_TRANSLATOR)

    def _preprocess(self, sentence):
        """
        Shared preprocessing pipeline: remove punctuation, tokenize, and POS tag.
        :param sentence: input sentence string
        :return: list of (word, tag) tuples
        """
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        return pos_tag(tokens)

    def _get_wordnet_pos(self, treebank_tag):
        """
        Helper method to convert Penn Treebank POS tags to WordNet POS tags.
        :param treebank_tag: a Penn Treebank tag (e.g., 'VBG', 'NN')
        :return: corresponding WordNet POS tag ('a', 'v', 'n', 'r') or None if no mapping
        """
        return self._WORDNET_POS_MAP.get(treebank_tag[0])
```