```python
class AutomaticGuitarSimulator:
    """
    This class is an automatic guitar simulator that can interpret 
    and play based on the input guitar sheet music.
    """

    def __init__(self, text) -> None:
        """
        Initialize the score to be played
        :param text: str, score to be played
        """
        self.play_text = text

    def interpret(self, display=False):
        """
        Interpret the music score to be played
        :param display: Bool, representing whether to print the interpreted score
        :return: list of dict, The dict includes two fields, Chord and Tune, which 
                 are letters and numbers, respectively. If the input is empty or 
                 contains only whitespace, an empty list is returned.
        >>> context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        >>> play_list = context.interpret(display = False)
        [{'Chord': 'C', 'Tune': '53231323'}, {'Chord': 'Em', 'Tune': '43231323'}, {'Chord': 'F', 'Tune': '43231323'}, {'Chord': 'G', 'Tune': '63231323'}]
        """
        if not self.play_text or not self.play_text.strip():
            return []

        tokens = self.play_text.strip().split()
        interpreted_score = []

        for token in tokens:
            # Find where the numerical tune starts (first digit)
            tune_index = 0
            for i, char in enumerate(token):
                if char.isdigit():
                    tune_index = i
                    break
            
            chord = token[:tune_index]
            tune = token[tune_index:]

            interpreted_score.append({"Chord": chord, "Tune": tune})

            if display:
                self.display(chord, tune)

        return interpreted_score

    def display(self, key, value):
        """
        Print out chord and play tune with following format: Normal Guitar Playing -- Chord: %s, Play Tune: %s
        :param key: str, chord
        :param value: str, play tune
        :return: str
        >>> context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        >>> context.display("C", "53231323")
        Normal Guitar Playing -- Chord: C, Play Tune: 53231323
        """
        result = f"Normal Guitar Playing -- Chord: {key}, Play Tune: {value}"
        print(result)
        return result
```