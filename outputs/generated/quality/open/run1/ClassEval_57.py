import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) 
    based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def _compute_rr(results):
        """Helper to compute Reciprocal Rank for a single query."""
        for i, val in enumerate(results):
            if val == 1:
                return 1.0 / (i + 1)
        return 0.0

    @staticmethod
    def _compute_ap(results, ground_truth_num):
        """Helper to compute Average Precision for a single query."""
        if ground_truth_num == 0:
            return 0.0
        
        score = 0.0
        hits = 0
        for i, val in enumerate(results):
            if val == 1:
                hits += 1
                score += hits / (i + 1)
        
        return score / ground_truth_num

    @staticmethod
    def mrr(data):
        """
        compute the MRR of the input data. MRR is a widely used evaluation index. It is the mean of reciprocal rank.
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),
         ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is tuple, return the RR of this query. if the input data is list of tuples, 
        return the average RR on all queries. The second return value is a list of RR for each input.
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        1.0, [1.0]
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.75, [1.0, 0.5]
        """
        # Normalize input to a list of tuples
        data_list = [data] if isinstance(data, tuple) else data
        
        # Calculate Reciprocal Rank for each query
        scores = [MetricsCalculator2._compute_rr(res) for res, gt in data_list]
        
        # Calculate mean of RRs
        mean_score = float(np.mean(scores)) if scores else 0.0
        
        return mean_score, scores

    @staticmethod
    def map(data):
        """
        compute the MAP of the input data. MAP is a widely used evaluation index. It is the mean of AP (average precision).
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num), 
         ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is tuple, return the AP of this query. if the input data is list of tuples, 
        return the average AP on all queries. The second return value is a list of AP for each input.
        >>> MetricsCalculator2.map(([1, 0, 1, 0], 4))
        0.41666666666666663, [0.41666666666666663]
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        # Normalize input to a list of tuples
        data_list = [data] if isinstance(data, tuple) else data
        
        # Calculate Average Precision for each query
        scores = [MetricsCalculator2._compute_ap(res, gt) for res, gt in data_list]
        
        # Calculate mean of APs
        mean_score = float(np.mean(scores)) if scores else 0.0
        
        return mean_score, scores
