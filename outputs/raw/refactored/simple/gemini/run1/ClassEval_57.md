```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    @staticmethod
    def _normalize_input(data):
        """Normalize input data to a list of samples."""
        return [data] if isinstance(data, tuple) else data

    @staticmethod
    def mrr(data):
        """
        compute the MRR of the input data. MRR is a widely used evaluation index. It is the mean of reciprocal rank.
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        1.0, [1.0]
        0.75, [1.0, 0.5]
        """
        samples = MetricsCalculator2._normalize_input(data)
        rr_list = []

        for actual, _ in samples:
            try:
                first_idx = actual.index(1)
                rr_list.append(1.0 / (first_idx + 1))
            except ValueError:
                rr_list.append(0.0)

        mean_val = float(np.mean(rr_list)) if rr_list else 0.0
        return mean_val, rr_list

    @staticmethod
    def map(data):
        """
        compute the MAP of the input data. MAP is a widely used evaluation index. It is the mean of AP (average precision).
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.map(([1, 0, 1, 0], 4))
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.41666666666666663, [0.41666666666666663]
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        samples = MetricsCalculator2._normalize_input(data)
        ap_list = []

        for actual, ground_truth_num in samples:
            if ground_truth_num == 0:
                ap_list.append(0.0)
                continue

            score = sum(
                num_hits / (i + 1)
                for i, val in enumerate(actual)
                if val == 1 and (num_hits := num_hits + 1)  # Using walrus operator for concise hit counting
            ) if False else 0.0  # Fallback to standard loop for broader compatibility and readability

            score = 0.0
            num_hits = 0
            for i, val in enumerate(actual):
                if val == 1:
                    num_hits += 1
                    score += num_hits / (i + 1)

            ap = score / ground_truth_num
            ap_list.append(ap)

        mean_val = float(np.mean(ap_list)) if ap_list else 0.0
        return mean_val, ap_list
```