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
        y_interp_results = []
        for xi in x_interp:
            # Find the interval [x[i], x[i+1]] that contains xi
            for i in range(len(x) - 1):
                if x[i] <= xi <= x[i+1]:
                    # Linear interpolation formula: y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
                    val = y[i] + (y[i+1] - y[i]) * (xi - x[i]) / (x[i+1] - x[i])
                    y_interp_results.append(val)
                    break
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
            # Find the interval [x[ix], x[ix+1]] that contains xi
            ix = -1
            for i in range(len(x) - 1):
                if x[i] <= xi <= x[i+1]:
                    ix = i
                    break
            
            # Find the interval [y[iy], y[iy+1]] that contains yi
            iy = -1
            for j in range(len(y) - 1):
                if y[j] <= yi <= y[j+1]:
                    iy = j
                    break
            
            if ix != -1 and iy != -1:
                x0, x1 = x[ix], x[ix+1]
                y0, y1 = y[iy], y[iy+1]
                
                # z[i][j] corresponds to x[i] and y[j]
                z00 = z[ix][iy]
                z10 = z[ix+1][iy]
                z01 = z[ix][iy+1]
                z11 = z[ix+1][iy+1]
                
                # Bilinear interpolation:
                # 1. Interpolate along the x-axis for both y-coordinates
                val_x0 = z00 + (z10 - z00) * (xi - x0) / (x1 - x0)
                val_x1 = z01 + (z11 - z01) * (xi - x0) / (x1 - x0)
                
                # 2. Interpolate along the y-axis using the results from step 1
                val = val_x0 + (val_x1 - val_x0) * (yi - y0) / (y1 - y0)
                z_interp_results.append(val)
                
        return z_interp_results
