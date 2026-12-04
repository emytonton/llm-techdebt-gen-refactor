```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def _normalize_data(data):
        """Helper to ensure data is handled as a list of tuples."""
        if isinstance(data, tuple):
            return [data]
        return data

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
        """
        samples = MetricsCalculator2._normalize_data(data)
        reciprocal_ranks = []

        for actual, _ in samples:
            rr = 0.0
            for i, val in enumerate(actual):
                if val == 1:
                    rr = 1.0 / (i + 1)
                    break
            reciprocal_ranks.append(rr)

        mean_mrr = float(np.mean(reciprocal_ranks))
        return mean_mrr, reciprocal_ranks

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
        """
        samples = MetricsCalculator2._normalize_data(data)
        average_precisions = []

        for actual, total_ground_truth in samples:
            if total_ground_truth == 0:
                average_precisions.append(0.0)
                continue

            score_sum = 0.0
            correct_found = 0

            for i, val in enumerate(actual):
                if val == 1:
                    correct_found += 1
                    precision_at_k = correct_found / (i + 1)
                    score_sum += precision_at_k

            ap = score_sum / min(total_ground_truth, len(actual)) if total_ground_truth > 0 else 0.0
            # If total_ground_truth can be greater than len(actual), average over total_ground_truth as per standard definitions,
            # or min(total_ground_truth, number of returned items). Here we follow standard AP formula divided by total_ground_truth.
            # Let's use total_ground_truth in the denominator.
            ap = score_sum / total_ground_truth
            average_precisions.append(ap)

        mean_map = float(np.mean(average_precisions))
        return mean_map, average_precisions
```