```python
import bisect
from typing import List


class Interpolation:
    """
    This is a class that implements the Linear interpolation operation of one-dimensional and two-dimensional data
    """

    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x: List[float], y: List[float], x_interp: List[float]) -> List[float]:
        """
        Linear interpolation of one-dimensional data
        :param x: The x-coordinate of the data point, list.
        :param y: The y-coordinate of the data point, list.
        :param x_interp: The x-coordinate of the interpolation point, list.
        :return: The y-coordinate of the interpolation point, list.
        >>> interpolation = Interpolation()
        >>> interpolation.interpolate_1d([1, 2, 3], [1, 2, 3], [1.5, 2.5])
        [1.5, 2.5]
        """
        if len(x) != len(y):
            raise ValueError("x and y must have the same length")
        if len(x) < 2:
            raise ValueError("At least two data points are required for interpolation")

        result = []
        for xp in x_interp:
            # Find the interval [x[i], x[i+1]] containing xp
            i = bisect.bisect_left(x, xp) - 1
            # Clamp to valid range (extrapolate using nearest segment if outside)
            i = max(0, min(i, len(x) - 2))

            x0, x1 = x[i], x[i + 1]
            y0, y1 = y[i], y[i + 1]

            # Linear interpolation formula
            if x1 == x0:
                yp = y0  # Avoid division by zero; fallback to y0
            else:
                yp = y0 + (y1 - y0) * (xp - x0) / (x1 - x0)
            result.append(yp)
        return result

    @staticmethod
    def interpolate_2d(x: List[float], y: List[float], z: List[List[float]],
                       x_interp: List[float], y_interp: List[float]) -> List[float]:
        """
        Linear interpolation of two-dimensional data (bilinear interpolation)
        :param x: The x-coordinate of the data point, list.
        :param y: The y-coordinate of the data point, list.
        :param z: The z-coordinate of the data point, list of lists (len(y) x len(x)).
        :param x_interp: The x-coordinate of the interpolation point, list.
        :param y_interp: The y-coordinate of the interpolation point, list.
        :return: The z-coordinate of the interpolation point, list.
        >>> interpolation = Interpolation()
        >>> interpolation.interpolate_2d([1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1.5, 2.5], [1.5, 2.5])
        [3.0, 7.0]
        """
        if len(z) != len(y) or any(len(row) != len(x) for row in z):
            raise ValueError("z must be a 2D list with dimensions len(y) x len(x)")
        if len(x) < 2 or len(y) < 2:
            raise ValueError("At least two data points in each dimension are required for interpolation")
        if len(x_interp) != len(y_interp):
            raise ValueError("x_interp and y_interp must have the same length")

        result = []
        for xp, yp in zip(x_interp, y_interp):
            # Find indices for the cell containing (xp, yp)
            j = bisect.bisect_left(x, xp) - 1
            i = bisect.bisect_left(y, yp) - 1

            # Clamp to valid cell indices (extrapolate using nearest cell if outside)
            j = max(0, min(j, len(x) - 2))
            i = max(0, min(i, len(y) - 2))

            x0, x1 = x[j], x[j + 1]
            y0, y1 = y[i], y[i + 1]

            z00 = z[i][j]
            z01 = z[i][j + 1]
            z10 = z[i + 1][j]
            z11 = z[i + 1][j + 1]

            # Bilinear interpolation
            # Interpolate in x direction at y0 and y1
            if x1 == x0:
                z0 = z00
                z1 = z10
            else:
                tx = (xp - x0) / (x1 - x0)
                z0 = z00 + (z01 - z00) * tx
                z1 = z10 + (z11 - z10) * tx

            # Interpolate in y direction
            if y1 == y0:
                zp = z0
            else:
                ty = (yp - y0) / (y1 - y0)
                zp = z0 + (z1 - z0) * ty

            result.append(zp)
        return result
```