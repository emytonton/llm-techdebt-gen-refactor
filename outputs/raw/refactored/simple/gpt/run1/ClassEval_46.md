```python
import bisect
from typing import List, Sequence


class Interpolation:
    """
    This class implements linear interpolation for one-dimensional and two-dimensional data.
    """

    def __init__(self):
        pass

    @staticmethod
    def _validate_1d_inputs(x: Sequence[float], y: Sequence[float]) -> None:
        """Validate inputs for 1D interpolation."""
        if len(x) != len(y):
            raise ValueError("x and y must have the same length")
        if len(x) < 2:
            raise ValueError("At least two data points are required for interpolation")

    @staticmethod
    def _validate_2d_inputs(
        x: Sequence[float], y: Sequence[float], z: Sequence[Sequence[float]]
    ) -> None:
        """Validate inputs for 2D interpolation."""
        nx, ny = len(x), len(y)
        if nx < 2 or ny < 2:
            raise ValueError("At least two data points in each dimension are required")
        if len(z) != nx:
            raise ValueError("z must have the same number of rows as x")
        for i, row in enumerate(z):
            if len(row) != ny:
                raise ValueError(f"Row {i} of z must have the same length as y")

    @staticmethod
    def _find_interval_index(coords: Sequence[float], value: float) -> int:
        """
        Find the left interval index for a value in a sorted coordinate array.
        Clamps to the first interval if value <= coords[0], and to the last interval if value >= coords[-1].
        """
        if value <= coords[0]:
            return 0
        if value >= coords[-1]:
            return len(coords) - 2
        # bisect_left returns the insertion point; subtract 1 to get the left interval index
        return bisect.bisect_left(coords, value) - 1

    @staticmethod
    def _linear_interpolate_single(
        x0: float, x1: float, y0: float, y1: float, xq: float
    ) -> float:
        """Perform linear interpolation for a single query point within a known interval."""
        return y0 + (y1 - y0) * (xq - x0) / (x1 - x0)

    @staticmethod
    def interpolate_1d(x, y, x_interp):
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
        x = list(x)
        y = list(y)
        x_interp = list(x_interp)

        Interpolation._validate_1d_inputs(x, y)

        result = []
        for xq in x_interp:
            if xq <= x[0]:
                result.append(y[0])
                continue
            if xq >= x[-1]:
                result.append(y[-1])
                continue

            i = Interpolation._find_interval_index(x, xq)
            x0, x1 = x[i], x[i + 1]
            y0, y1 = y[i], y[i + 1]
            yq = Interpolation._linear_interpolate_single(x0, x1, y0, y1, xq)
            result.append(yq)

        return result

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        """
        Linear interpolation of two-dimensional data (bilinear interpolation)
        :param x: The x-coordinate of the data point, list.
        :param y: The y-coordinate of the data point, list.
        :param z: The z-coordinate of the data point, list of lists (matrix).
        :param x_interp: The x-coordinate of the interpolation point, list.
        :param y_interp: The y-coordinate of the interpolation point, list.
        :return: The z-coordinate of the interpolation point, list.
        >>> interpolation = Interpolation()
        >>> interpolation.interpolate_2d([1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1.5, 2.5], [1.5, 2.5])
        [3.0, 7.0]
        """
        x = list(x)
        y = list(y)
        x_interp = list(x_interp)
        y_interp = list(y_interp)

        Interpolation._validate_2d_inputs(x, y, z)

        if len(x_interp) != len(y_interp):
            raise ValueError("x_interp and y_interp must have the same length")

        result = []
        for xq, yq in zip(x_interp, y_interp):
            # Find interval indices with clamping
            ix = Interpolation._find_interval_index(x, xq)
            iy = Interpolation._find_interval_index(y, yq)

            x0, x1 = x[ix], x[ix + 1]
            y0, y1 = y[iy], y[iy + 1]

            # Values at the four corners of the cell
            z00 = z[ix][iy]
            z10 = z[ix + 1][iy]
            z01 = z[ix][iy + 1]
            z11 = z[ix + 1][iy + 1]

            # Interpolate in x direction for the two y rows
            fx0 = Interpolation._linear_interpolate_single(x0, x1, z00, z10, xq)
            fx1 = Interpolation._linear_interpolate_single(x0, x1, z01, z11, xq)

            # Interpolate in y direction
            f = Interpolation._linear_interpolate_single(y0, y1, fx0, fx1, yq)
            result.append(f)

        return result
```