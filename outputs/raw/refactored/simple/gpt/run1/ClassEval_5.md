```python
import re
from typing import List, Dict, Optional, Tuple


class AutomaticGuitarSimulator:
    _TOKEN_PATTERN = re.compile(r'^([A-Za-z]+)(\d+)$')

    def __init__(self, text: str) -> None:
        """
        Initialize the score to be played
        :param text: str, score to be played
        """
        self.play_text = text

    def interpret(self, display: bool = False) -> List[Dict[str, str]]:
        """
        Interpret the music score to be played
        :param display: bool, representing whether to print the interpreted score
        :return: list of dict, The dict includes two fields, Chord and Tune, which are letters and numbers, respectively.
                 If the input is empty or contains only whitespace, an empty list is returned.
        >>> context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        >>> play_list = context.interpret(display = False)
        [{'Chord': 'C', 'Tune': '53231323'}, {'Chord': 'Em', 'Tune': '43231323'}, {'Chord': 'F', 'Tune': '43231323'}, {'Chord': 'G', 'Tune': '63231323'}]
        """
        if not self.play_text or not self.play_text.strip():
            return []

        tokens = self.play_text.split()
        parsed_tokens = [self._parse_token(token) for token in tokens]
        result = [{'Chord': chord, 'Tune': tune} for chord, tune in parsed_tokens if chord and tune]

        if display:
            for item in result:
                self.display(item['Chord'], item['Tune'])

        return result

    def display(self, key: str, value: str) -> str:
        """
        Print out chord and play tune with following format: Normal Guitar Playing -- Chord: %s, Play Tune: %s
        :param key: str, chord
        :param value: str, play tune
        :return: str
        >>> context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        >>> context.display("C", "53231323")
        Normal Guitar Playing -- Chord: C, Play Tune: 53231323
        """
        output = f"Normal Guitar Playing -- Chord: {key}, Play Tune: {value}"
        print(output)
        return output

    def _parse_token(self, token: str) -> Tuple[str, str]:
        """
        Parse a single token into chord and tune components.
        :param token: str, a token from the play text (e.g., "C53231323")
        :return: tuple of (chord, tune). Returns empty strings if parsing fails.
        """
        match = self._TOKEN_PATTERN.match(token)
        if match:
            return match.group(1), match.group(2)
        return "", ""
```