```python
import re


class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        """
        Initialize the score to be played
        :param text: str, score to be played
        """
        self.play_text = text

    def interpret(self, display=False):
        """
        Interpret the music score to be played
        :param display: bool, representing whether to print the interpreted score
        :return: list of dict, each dict includes two fields: Chord (letters) and Tune (numbers).
                 If the input is empty or contains only whitespace, an empty list is returned.
        """
        if not self.play_text or self.play_text.isspace():
            return []

        tokens = self.play_text.split()
        play_list = []
        pattern = re.compile(r'^([A-Za-z]+)(\d+)$')

        for token in tokens:
            match = pattern.match(token)
            if match:
                chord = match.group(1)
                tune = match.group(2)
                play_list.append({'Chord': chord, 'Tune': tune})

        if display:
            for item in play_list:
                print(self.display(item['Chord'], item['Tune']))

        return play_list

    def display(self, key, value):
        """
        Print out chord and play tune with following format:
        Normal Guitar Playing -- Chord: %s, Play Tune: %s
        :param key: str, chord
        :param value: str, play tune
        :return: str
        """
        return f"Normal Guitar Playing -- Chord: {key}, Play Tune: {value}"
```