```python
import numpy as np
from typing import List, Dict, Any

class VectorUtil:
    """
    The class provides vector operations, including calculating similarity, cosine similarities, average similarity, and IDF weights.
    """

    @staticmethod
    def similarity(vector_1: np.ndarray, vector_2: np.ndarray) -> float:
        """
        Compute the cosine similarity between one vector and another vector.
        :param vector_1: numpy.ndarray, Vector from which similarities are to be computed, expected shape (dim,).
        :param vector_2: numpy.ndarray, Vector from which similarities are to be computed, expected shape (dim,).
        :return: float, Cosine similarity between `vector_1` and `vector_2`.
        >>> vector_1 = np.array([1, 1])
        >>> vector_2 = np.array([1, 0])
        >>> VectorUtil.similarity(vector_1, vector_2)
        0.7071067811865475
        """
        norm1 = np.linalg.norm(vector_1)
        norm2 = np.linalg.norm(vector_2)
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return float(np.dot(vector_1, vector_2) / (norm1 * norm2))

    @staticmethod
    def cosine_similarities(vector_1: np.ndarray, vectors_all: List[np.ndarray]) -> np.ndarray:
        """
        Compute cosine similarities between one vector and a set of other vectors.
        :param vector_1: numpy.ndarray, Vector from which similarities are to be computed, expected shape (dim,).
        :param vectors_all: list of numpy.ndarray, For each row in vectors_all, distance from vector_1 is computed, expected shape (num_vectors, dim).
        :return: numpy.ndarray, Contains cosine similarity between `vector_1` and each row in `vectors_all`, shape (num_vectors,).
        >>> vector1 = np.array([1, 2, 3])
        >>> vectors_all = [np.array([4, 5, 6]), np.array([7, 8, 9])]
        >>> VectorUtil.cosine_similarities(vector1, vectors_all)
        [0.97463185 0.95941195]
        """
        vectors_all = np.asarray(vectors_all)
        norm1 = np.linalg.norm(vector_1)
        norms_all = np.linalg.norm(vectors_all, axis=1)
        dot_products = np.dot(vectors_all, vector_1)
        # Avoid division by zero
        with np.errstate(divide='ignore', invalid='ignore'):
            similarities = dot_products / (norm1 * norms_all)
            similarities = np.nan_to_num(similarities, nan=0.0, posinf=0.0, neginf=0.0)
        return similarities

    @staticmethod
    def n_similarity(vector_list_1: List[np.ndarray], vector_list_2: List[np.ndarray]) -> float:
        """
        Compute cosine similarity between two sets of vectors.
        :param vector_list_1: list of numpy vector
        :param vector_list_2: list of numpy vector
        :return: float, Cosine similarity between the mean vectors of `vector_list_1` and `vector_list_2`.
        >>> vector_list1 = [np.array([1, 2, 3]), np.array([4, 5, 6])]
        >>> vector_list2 = [np.array([7, 8, 9]), np.array([10, 11, 12])]
        >>> VectorUtil.n_similarity(vector_list1, vector_list2)
        0.9897287473881233
        """
        mean1 = np.mean(vector_list_1, axis=0)
        mean2 = np.mean(vector_list_2, axis=0)
        return VectorUtil.similarity(mean1, mean2)

    @staticmethod
    def compute_idf_weight_dict(total_num: int, number_dict: Dict[Any, float]) -> Dict[Any, float]:
        """
        Calculate log(total_num+1/count+1) for each count in number_dict
        :param total_num: int
        :param number_dict: dict
        :return: dict
        >>> num_dict = {'key1':0.1, 'key2':0.5}
        >>> VectorUtil.compute_idf_weight_dict(2, num_dict)
        {'key1': 1.0033021088637848, 'key2': 0.6931471805599453}
        """
        return {key: np.log((total_num + 1) / (value + 1)) for key, value in number_dict.items()}
```