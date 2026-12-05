```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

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
        def _compute_rr(results, _):
            """Compute reciprocal rank for a single query."""
            for idx, val in enumerate(results):
                if val == 1:
                    return 1.0 / (idx + 1)
            return 0.0

        if isinstance(data, tuple):
            # Single query: (results, ground_truth_num)
            rr = _compute_rr(data[0], data[1])
            return rr, [rr]
        elif isinstance(data, list):
            # Multiple queries: list of (results, ground_truth_num)
            rr_list = [_compute_rr(results, gt) for results, gt in data]
            avg_rr = np.mean(rr_list) if rr_list else 0.0
            return avg_rr, rr_list
        else:
            raise TypeError("Input data must be a tuple or a list of tuples.")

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
        def _compute_ap(results, ground_truth_num):
            """Compute average precision for a single query."""
            if ground_truth_num == 0:
                return 0.0
            relevant_count = 0
            sum_precision = 0.0
            for idx, val in enumerate(results):
                if val == 1:
                    relevant_count += 1
                    precision_at_k = relevant_count / (idx + 1)
                    sum_precision += precision_at_k
            return sum_precision / ground_truth_num

        if isinstance(data, tuple):
            # Single query
            ap = _compute_ap(data[0], data[1])
            return ap, [ap]
        elif isinstance(data, list):
            # Multiple queries
            ap_list = [_compute_ap(results, gt) for results, gt in data]
            avg_ap = np.mean(ap_list) if ap_list else 0.0
            return avg_ap, ap_list
        else:
            raise TypeError("Input data must be a tuple or a list of tuples.")
```