```python
import string
import nltk
from nltk import pos_tag, word_tokenize
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer

# Ensure required NLTK data are available
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)


class Lemmatization:
    """
    This is a class about Lemmatization, which utilizes the nltk library to perform
    lemmatization and part-of-speech tagging on sentences, as well as remove punctuation.
    """

    # Mapping from Treebank POS prefix to WordNet POS
    _POS_MAPPING = {
        'J': wordnet.ADJ,
        'V': wordnet.VERB,
        'N': wordnet.NOUN,
        'R': wordnet.ADV
    }

    def __init__(self):
        """
        Creates a WordNetLemmatizer object and stores it in the self.lemmatizer member variable.
        """
        self.lemmatizer = WordNetLemmatizer()

    def remove_punctuation(self, sentence):
        """
        Removes punctuation from the input text.
        :param sentence: a sentence str
        :return: str, sentence without any punctuation
        >>> lemmatization = Lemmatization()
        >>> lemmatization.remove_punctuation("I am running in a race.")
        'I am running in a race'
        """
        return "".join(ch for ch in sentence if ch not in string.punctuation)

    def get_pos_tag(self, sentence):
        """
        Remove punctuations of the sentence and tokenizes the input sentence, mark the part of speech tag of each word.
        :param sentence: a sentence str
        :return: list, part of speech tag of each word in the sentence.
        >>> lemmatization = Lemmatization()
        >>> lemmatization.get_pos_tag("I am running in a race.")
        ['PRP', 'VBP', 'VBG', 'IN', 'DT', 'NN']
        """
        _, tagged_tokens = self._process_sentence(sentence)
        return [tag for _, tag in tagged_tokens]

    def _get_wordnet_pos(self, treebank_tag):
        """
        Maps treebank POS tags to WordNet POS tags.
        """
        return self._POS_MAPPING.get(treebank_tag[0], wordnet.NOUN)

    def _process_sentence(self, sentence):
        """
        Helper method to remove punctuation, tokenize, and POS tag a sentence
        to reduce code duplication.
        """
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        return tokens, pos_tag(tokens)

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
        _, tagged_tokens = self._process_sentence(sentence)
        
        return [
            self.lemmatizer.lemmatize(word, pos=self._get_wordnet_pos(tag))
            for word, tag in tagged_tokens
        ]
```