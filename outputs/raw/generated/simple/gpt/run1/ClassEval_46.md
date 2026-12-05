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
        # Ensure inputs are lists
        x = list(x)
        y = list(y)
        x_interp = list(x_interp)
        
        n = len(x)
        if n != len(y):
            raise ValueError("x and y must have the same length")
        if n < 2:
            raise ValueError("At least two data points are required for interpolation")
        
        result = []
        for xq in x_interp:
            # Clamp to the range of x
            if xq <= x[0]:
                result.append(y[0])
                continue
            if xq >= x[-1]:
                result.append(y[-1])
                continue
            
            # Find the interval [x[i], x[i+1]] containing xq
            i = 0
            while i < n - 1 and x[i+1] < xq:
                i += 1
            
            # Linear interpolation
            x0, x1 = x[i], x[i+1]
            y0, y1 = y[i], y[i+1]
            yq = y0 + (y1 - y0) * (xq - x0) / (x1 - x0)
            result.append(yq)
        
        return result

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        """
        Linear interpolation of two-dimensional data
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
        
        nx = len(x)
        ny = len(y)
        
        if nx < 2 or ny < 2:
            raise ValueError("At least two data points in each dimension are required")
        if len(z) != nx:
            raise ValueError("z must have the same number of rows as x")
        for row in z:
            if len(row) != ny:
                raise ValueError("Each row of z must have the same length as y")
        if len(x_interp) != len(y_interp):
            raise ValueError("x_interp and y_interp must have the same length")
        
        result = []
        for xq, yq in zip(x_interp, y_interp):
            # Clamp xq to the range of x
            if xq <= x[0]:
                ix = 0
            elif xq >= x[-1]:
                ix = nx - 2
            else:
                ix = 0
                while ix < nx - 1 and x[ix+1] < xq:
                    ix += 1
            
            # Clamp yq to the range of y
            if yq <= y[0]:
                iy = 0
            elif yq >= y[-1]:
                iy = ny - 2
            else:
                iy = 0
                while iy < ny - 1 and y[iy+1] < yq:
                    iy += 1
            
            # Bilinear interpolation
            x0, x1 = x[ix], x[ix+1]
            y0, y1 = y[iy], y[iy+1]
            
            z00 = z[ix][iy]
            z10 = z[ix+1][iy]
            z01 = z[ix][iy+1]
            z11 = z[ix+1][iy+1]
            
            # Interpolate in x direction
            fx0 = z00 + (z10 - z00) * (xq - x0) / (x1 - x0)
            fx1 = z01 + (z11 - z01) * (xq - x0) / (x1 - x0)
            
            # Interpolate in y direction
            f = fx0 + (fx1 - fx0) * (yq - y0) / (y1 - y0)
            result.append(f)
        
        return result
```