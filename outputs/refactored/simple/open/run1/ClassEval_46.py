class Interpolation:
    """
    This is a class that implements the Linear interpolation operation of one-dimensional and two-dimensional data
    """

    @staticmethod
    def _find_interval(coords, val):
        """
        Helper method to find the index i such that coords[i] <= val <= coords[i+1].
        Returns None if no such interval is found.
        """
        for i in range(len(coords) - 1):
            if coords[i] <= val <= coords[i+1]:
                return i
        return None

    @staticmethod
    def _linear_interpolate(x0, x1, y0, y1, x_val):
        """
        Helper method to perform the linear interpolation formula:
        y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        """
        return y0 + (y1 - y0) * (x_val - x0) / (x1 - x0)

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
        y_interp_results = []
        for xi in x_interp:
            idx = Interpolation._find_interval(x, xi)
            if idx is not None:
                val = Interpolation._linear_interpolate(x[idx], x[idx+1], y[idx], y[idx+1], xi)
                y_interp_results.append(val)
        return y_interp_results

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
        z_interp_results = []
        for xi, yi in zip(x_interp, y_interp):
            ix = Interpolation._find_interval(x, xi)
            iy = Interpolation._find_interval(y, yi)

            if ix is not None and iy is not None:
                # Bilinear interpolation is performed by interpolating linearly in one direction,
                # and then interpolating the results in the other direction.
                
                # 1. Interpolate along the x-axis for both y-coordinates
                val_x0 = Interpolation._linear_interpolate(x[ix], x[ix+1], z[ix][iy], z[ix+1][iy], xi)
                val_x1 = Interpolation._linear_interpolate(x[ix], x[ix+1], z[ix][iy+1], z[ix+1][iy+1], xi)
                
                # 2. Interpolate along the y-axis using the results from step 1
                val = Interpolation._linear_interpolate(y[iy], y[iy+1], val_x0, val_x1, yi)
                z_interp_results.append(val)
                
        return z_interp_results
