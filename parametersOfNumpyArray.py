# Parameters of a Numpy Array

# 1. Axis: represents a dimension of an array.
# Axis 0 -> Rows (first dimension)
# Axis 1 -> Columns (second dimension)
# Axis 2 -> Third dimension in a 3D array

# 2. Shape: indicates the number of elements along each dimension. It is returned as a tuple.
# import numpy as np
# arr = np.array([ [0, 4, 2],
#                  [3, 4, 5],
#                  [23, 4, 5],
#                  [2, 34, 5],
#                  [5, 6, 7] ])
# print(arr.shape)

# 3. Rank: number of dimensions (axes) it has.
# A one-dimensional array has rank 1.
# A two-dimensional array has rank 2.
# A three-dimensional array has rank 3.
# np.array([1, 2, 3])      # Rank 1
# np.array([[1, 2], [3, 4]])  # Rank 2

# 4. Data Type (dtype): property specifies the type of data stored in an array, such as integers, floating-point numbers, or strings.
# import numpy as np
# arr1 = np.array([[0, 4, 2]])
# arr2 = np.array([0.2, 0.4, 2.4])
# print("Data type of array 1:", arr1.dtype) # Data type of array 1: int64
# print("Data type of array 2:", arr2.dtype) # Data type of array 2: float64