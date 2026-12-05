class Interpolation:
    """
    This is a class that implements the Linear interpolation operation of one-dimensional and two-dimensional data
    """

    def __init__(self):
        pass

    @staticmethod
    def _linear_interp(x0, x1, y0, y1, x_val):
        """
        Helper method to perform basic linear interpolation between two points.
        """
        if x1 == x0:
            return float(y0)
        return y0 + (x_val - x0) * (y1 - y0) / (x1 - x0)

    @staticmethod
    def _get_interval_index(coords, val):
        """
        Helper method to find the index i such that coords[i] <= val <= coords[i+1].
        """
        for i in range(len(coords) - 1):
            if coords[i] <= val <= coords[i + 1]:
                return i
        # Clamp to the first or last interval if value is out of bounds
        if val < coords[0]:
            return 0
        return len(coords) - 2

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
        results = []
        for xi in x_interp:
            idx = Interpolation._get_interval_index(x, xi)
            val = Interpolation._linear_interp(x[idx], x[idx + 1], y[idx], y[idx + 1], xi)
            results.append(val)
        return results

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
        results = []
        for xi, yi in zip(x_interp, y_interp):
            # Find the bounding indices for x and y
            i = Interpolation._get_interval_index(x, xi)
            j = Interpolation._get_interval_index(y, yi)

            # Bilinear interpolation:
            # 1. Interpolate along the x-axis for the two bounding y-coordinates
            z_low = Interpolation._linear_interp(x[i], x[i + 1], z[i][j], z[i + 1][j], xi)
            z_high = Interpolation._linear_interp(x[i], x[i + 1], z[i][j + 1], z[i + 1][j + 1], xi)

            # 2. Interpolate along the y-axis between the two results
            z_val = Interpolation._linear_interp(y[j], y[j + 1], z_low, z_high, yi)
            results.append(z_val)

        return results
