```python
from typing import List, Tuple


class MetricsCalculator:
    """
    The class calculates precision, recall, F1 score, and accuracy based on predicted and true labels.
    """

    def __init__(self) -> None:
        """
        Initialize the number of all four samples to 0
        """
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0

    def update(self, predicted_labels: List[int], true_labels: List[int]) -> None:
        """
        Update the number of all four samples (true_positives, false_positives, false_negatives, true_negatives)
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: None, change the number of corresponding samples
        >>> mc = MetricsCalculator()
        >>> mc.update([1, 1, 0, 0], [1, 0, 0, 1])
        (mc.true_positives, mc.false_positives, mc.false_negatives, mc.true_negatives) == (1, 1, 1, 1)
        True
        """
        tp, fp, fn, tn = self._compute_counts(predicted_labels, true_labels)
        self.true_positives += tp
        self.false_positives += fp
        self.false_negatives += fn
        self.true_negatives += tn

    @staticmethod
    def _compute_counts(predicted_labels: List[int], true_labels: List[int]) -> Tuple[int, int, int, int]:
        """
        Compute confusion matrix counts for the given labels.
        :param predicted_labels: list of predicted binary labels (0 or 1)
        :param true_labels: list of true binary labels (0 or 1)
        :return: tuple (tp, fp, fn, tn)
        """
        tp = fp = fn = tn = 0
        for pred, true in zip(predicted_labels, true_labels):
            if pred == 1 and true == 1:
                tp += 1
            elif pred == 1 and true == 0:
                fp += 1
            elif pred == 0 and true == 1:
                fn += 1
            elif pred == 0 and true == 0:
                tn += 1
        return tp, fp, fn, tn

    def precision(self, predicted_labels: List[int], true_labels: List[int]) -> float:
        """
        Calculate precision
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.precision([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        tp, fp, _, _ = self._compute_counts(predicted_labels, true_labels)
        if tp + fp == 0:
            return 0.0
        return tp / (tp + fp)

    def recall(self, predicted_labels: List[int], true_labels: List[int]) -> float:
        """
        Calculate recall
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.recall([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        tp, _, fn, _ = self._compute_counts(predicted_labels, true_labels)
        if tp + fn == 0:
            return 0.0
        return tp / (tp + fn)

    def f1_score(self, predicted_labels: List[int], true_labels: List[int]) -> float:
        """
        Calculate f1 score, which is the harmonic mean of precision and recall
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.f1_score([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        p = self.precision(predicted_labels, true_labels)
        r = self.recall(predicted_labels, true_labels)
        if p + r == 0:
            return 0.0
        return 2 * p * r / (p + r)

    def accuracy(self, predicted_labels: List[int], true_labels: List[int]) -> float:
        """
        Calculate accuracy
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.accuracy([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        tp, fp, fn, tn = self._compute_counts(predicted_labels, true_labels)
        total = tp + fp + fn + tn
        if total == 0:
            return 0.0
        return (tp + tn) / total
```