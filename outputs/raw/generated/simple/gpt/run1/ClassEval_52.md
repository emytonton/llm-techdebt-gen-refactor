```python
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
import string


nltk.download('averaged_perceptron_tagger')
nltk.download('punkt')
nltk.download('wordnet')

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
        # Remove punctuation
        clean_sentence = self.remove_punctuation(sentence)
        # Tokenize
        tokens = word_tokenize(clean_sentence)
        # Get POS tags
        tagged = pos_tag(tokens)
        # Map POS tags to WordNet POS tags
        lemmatized = []
        for word, tag in tagged:
            wn_tag = self._get_wordnet_pos(tag)
            if wn_tag:
                lemma = self.lemmatizer.lemmatize(word, pos=wn_tag)
            else:
                lemma = self.lemmatizer.lemmatize(word)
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
        clean_sentence = self.remove_punctuation(sentence)
        tokens = word_tokenize(clean_sentence)
        tagged = pos_tag(tokens)
        return [tag for _, tag in tagged]

    def remove_punctuation(self, sentence):
        """
        Removes punctuation from the input text.
        :param sentence: a sentence str
        :return: str, sentence without any punctuation
        >>> lemmatization = Lemmatization()
        >>> lemmatization.remove_punctuation("I am running in a race.")
        'I am running in a race'

        """
        # Create a translation table to remove punctuation
        translator = str.maketrans('', '', string.punctuation)
        return sentence.translate(translator)

    def _get_wordnet_pos(self, treebank_tag):
        """
        Helper method to convert Penn Treebank POS tags to WordNet POS tags.
        """
        if treebank_tag.startswith('J'):
            return 'a'  # adjective
        elif treebank_tag.startswith('V'):
            return 'v'  # verb
        elif treebank_tag.startswith('N'):
            return 'n'  # noun
        elif treebank_tag.startswith('R'):
            return 'r'  # adverb
        else:
            return None  # default to noun in lemmatizer
```