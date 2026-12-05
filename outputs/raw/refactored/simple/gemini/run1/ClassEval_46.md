```python
import bisect


class Interpolation:
    """
    This is a class that implements the Linear interpolation operation of one-dimensional and two-dimensional data
    """

    @staticmethod
    def _find_interval(coords, value):
        """Finds the bounding interval indices and values for a given coordinate."""
        if value <= coords[0]:
            return 0, 0, coords[0], coords[0]
        if value >= coords[-1]:
            last_idx = len(coords) - 1
            return last_idx, last_idx, coords[-1], coords[-1]

        idx = bisect.bisect_right(coords, value)
        return idx - 1, idx, coords[idx - 1], coords[idx]

    @staticmethod
    def _linear_interpolate(x0, x1, y0, y1, x):
        """Performs a 1D linear interpolation."""
        if x1 == x0:
            return y0
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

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
        result = []
        for xi in x_interp:
            x0_idx, x1_idx, x0, x1 = Interpolation._find_interval(x, xi)
            yi = Interpolation._linear_interpolate(
                x0, x1, y[x0_idx], y[x1_idx], xi
            )
            result.append(yi)
        return result

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        """
        Linear interpolation of two-dimensional data
        :param x: The x-coordinate of the data point, list.
        :param y: The y-coordinate of the data point, list.
        :param z: The z-coordinate of the data point, list.
        :param x_interp: The x-coordinate of the interpolation point, list.
        :param y_interp: The y-coordinate of the interpolation point, list.
        :return: The z-coordinate of the interpolation point, list.
        >>> interpolation = Interpolation()
        >>> interpolation.interpolate_2d([1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1.5, 2.5], [1.5, 2.5])
        [3.0, 7.0]
        """
        result = []
        for xi, yi in zip(x_interp, y_interp):
            x0_idx, x1_idx, x0, x1 = Interpolation._find_interval(x, xi)
            y0_idx, y1_idx, y0, y1 = Interpolation._find_interval(y, yi)

            z00 = z[y0_idx][x0_idx]
            z01 = z[y0_idx][x1_idx]
            z10 = z[y1_idx][x0_idx]
            z11 = z[y1_idx][x1_idx]

            # Interpolate along x for both y bounds
            zx0 = Interpolation._linear_interpolate(x0, x1, z00, z01, xi)
            zx1 = Interpolation._linear_interpolate(x0, x1, z10, z11, xi)

            # Interpolate along y using the x-interpolated results
            zi = Interpolation._linear_interpolate(y0, y1, zx0, zx1, yi)

            result.append(zi)
        return result
```