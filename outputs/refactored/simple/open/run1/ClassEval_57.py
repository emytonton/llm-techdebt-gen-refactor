import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) 
    based on input data, where MRR measures the ranking quality and MAP measures the average precision.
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
        1.0, [1.0]
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.75, [1.0, 0.5]
        """
        normalized_data = MetricsCalculator2._ensure_list(data)
        rrs = [MetricsCalculator2._calculate_rr(results) for results, _ in normalized_data]
        
        mean_rr = float(np.mean(rrs)) if rrs else 0.0
        return mean_rr, rrs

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
        0.41666666666666663, [0.41666666666666663]
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        normalized_data = MetricsCalculator2._ensure_list(data)
        aps = [MetricsCalculator2._calculate_ap(results, gt_num) for results, gt_num in normalized_data]
        
        mean_ap = float(np.mean(aps)) if aps else 0.0
        return mean_ap, aps

    @staticmethod
    def _ensure_list(data):
        """Ensures the input data is a list of tuples."""
        return [data] if isinstance(data, tuple) else data

    @staticmethod
    def _calculate_rr(results):
        """Calculates the Reciprocal Rank for a single result set."""
        for i, val in enumerate(results):
            if val == 1:
                return 1.0 / (i + 1)
        return 0.0

    @staticmethod
    def _calculate_ap(results, gt_num):
        """Calculates the Average Precision for a single result set."""
        if gt_num <= 0:
            return 0.0
            
        hits = 0
        sum_prec = 0.0
        for i, val in enumerate(results):
            if val == 1:
                hits += 1
                sum_prec += hits / (i + 1)
        
        return sum_prec / gt_num
