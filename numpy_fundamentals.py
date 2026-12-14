# numpy is a fundamental package for scientific computing in Python.
# It provides support for large, multi-dimensional arrays and matrices, along with a collection of mathematical functions to operate on these arrays efficiently.

# it can include - array creation and manipulation, mathematical operations, linear algebra, random number generation, and more.

import numpy as np
numpy_array = np.array([1, 2, 3, 4, 5])
print(numpy_array)

# Creating a 2D array
two_d_array = np.array([[1, 2, 3], [4, 5, 6]])
print(two_d_array)      

# 3d array
three_d_array = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(three_d_array)

# dtype parameter, whihch specifies the data type  and size of the elements in the array. 
# For example, you can create an array of integers, floats, or even complex numbers.
int_array = np.array([1, 2, 3], dtype=np.int32)
print(int_array)

float_array = np.array([1.0, 2.0, 3.0], dtype=np.float64)
print(float_array)

empty_list = []
for i in range(5):
    empty_list.append(i)
print(empty_list)

#or
np.arange