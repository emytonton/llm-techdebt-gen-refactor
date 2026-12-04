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
        if not x or not y or not x_interp:
            return []

        # Ensure data is sorted by x
        combined = sorted(zip(x, y))
        sorted_x, sorted_y = zip(*combined)

        results = []
        for xi in x_interp:
            # Handle points outside the range by clamping to the boundary
            if xi <= sorted_x[0]:
                results.append(float(sorted_y[0]))
                continue
            if xi >= sorted_x[-1]:
                results.append(float(sorted_y[-1]))
                continue

            # Find the interval [x_i, x_{i+1}] containing xi
            for i in range(len(sorted_x) - 1):
                if sorted_x[i] <= xi <= sorted_x[i + 1]:
                    x0, x1 = sorted_x[i], sorted_x[i + 1]
                    y0, y1 = sorted_y[i], sorted_y[i + 1]
                    # Linear interpolation formula
                    yi = y0 + (y1 - y0) * (xi - x0) / (x1 - x0)
                    results.append(float(yi))
                    break

        return results

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        """
        Linear interpolation of two-dimensional data
        :param x: The x-coordinate of the data point, list.
        :param y: The y-coordinate of the data point, list.
        :param z: The z-coordinate of the data point, list (2D list).
        :param x_interp: The x-coordinate of the interpolation point, list.
        :param y_interp: The y-coordinate of the interpolation point, list.
        :return: The z-coordinate of the interpolation point, list.
        >>> interpolation = Interpolation()
        >>> interpolation.interpolate_2d([1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1.5, 2.5], [1.5, 2.5])
        [3.0, 7.0]

        """
        if not x or not y or not z or not x_interp or not y_interp:
            return []

        # Pair x_interp and y_interp together
        points = zip(x_interp, y_interp)
        results = []

        for xi, yi in points:
            # Clamp x and y to grid boundaries
            cx = max(x[0], min(xi, x[-1]))
            cy = max(y[0], min(yi, y[-1]))

            # Find x indices
            x_idx = 0
            for i in range(len(x) - 1):
                if x[i] <= cx <= x[i + 1]:
                    x_idx = i
                    break
            else:
                if cx >= x[-1]:
                    x_idx = len(x) - 2

            # Find y indices
            y_idx = 0
            for j in range(len(y) - 1):
                if y[j] <= cy <= y[j + 1]:
                    y_idx = j
                    break
            else:
                if cy >= y[-1]:
                    y_idx = len(y) - 2

            x0, x1 = x[x_idx], x[x_idx + 1]
            y0, y1 = y[y_idx], y[y_idx + 1]

            z00 = z[x_idx][y_idx]
            z01 = z[x_idx][y_idx + 1]
            z10 = z[x_idx + 1][y_idx]
            z11 = z[x_idx + 1][y_idx + 1]

            # Bilinear interpolation
            # Interpolate along x for y0 and y1
            if x1 == x0:
                R1 = float(z00)
                R2 = float(z10)
            else:
                R1 = z00 + (z10 - z00) * (cx - x0) / (x1 - x0)
                R2 = z01 + (z11 - z01) * (cx - x0) / (x1 - x0)

            # Interpolate along y
            if y1 == y0:
                zi = R1
            else:
                zi = R1 + (R2 - R1) * (cy - y0) / (y1 - y0)

            results.append(float(zi))

        return results
```