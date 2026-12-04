```python
class Interpolation:
    """
    This is a class that implements the Linear interpolation operation of one-dimensional and two-dimensional data
    """

    def __init__(self):
        pass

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
        import bisect

        result = []
        for xi in x_interp:
            if xi <= x[0]:
                result.append(y[0])
            elif xi >= x[-1]:
                result.append(y[-1])
            else:
                idx = bisect.bisect_right(x, xi)
                x0, x1 = x[idx - 1], x[idx]
                y0, y1 = y[idx - 1], y[idx]
                yi = y0 + (y1 - y0) * (xi - x0) / (x1 - x0)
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
        import bisect

        result = []
        for xi, yi in zip(x_interp, y_interp):
            # Clamp xi and yi to the grid boundaries
            xi_c = max(x[0], min(x[-1], xi))
            yi_c = max(y[0], min(y[-1], yi))

            # Find x interval
            if xi_c == x[-1]:
                x_idx = len(x) - 1
                x0 = x1 = x[-1]
            else:
                x_idx = bisect.bisect_right(x, xi_c)
                x0, x1 = x[x_idx - 1], x[x_idx]

            # Find y interval
            if yi_c == y[-1]:
                y_idx = len(y) - 1
                y0 = y1 = y[-1]
            else:
                y_idx = bisect.bisect_right(y, yi_c)
                y0, y1 = y[y_idx - 1], y[y_idx]

            x_low_idx = x_idx - 1 if x1 != x0 else x_idx
            x_high_idx = x_idx
            y_low_idx = y_idx - 1 if y1 != y0 else y_idx
            y_high_idx = y_idx

            z00 = z[y_low_idx][x_low_idx]
            z01 = z[y_low_idx][x_high_idx]
            z10 = z[y_high_idx][x_low_idx]
            z11 = z[y_high_idx][x_high_idx]

            # Interpolate along x for y0 and y1
            if x1 == x0:
                zx0 = z00
                zx1 = z10
            else:
                zx0 = z00 + (z01 - z00) * (xi_c - x0) / (x1 - x0)
                zx1 = z10 + (z11 - z10) * (xi_c - x0) / (x1 - x0)

            # Interpolate along y
            if y1 == y0:
                zi = zx0
            else:
                zi = zx0 + (zx1 - zx0) * (yi_c - y0) / (y1 - y0)

            result.append(zi)
        return result
```