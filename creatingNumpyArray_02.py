# np.random.rand(): Creates an array of specified shape and fills it with random values sampled from a uniform distribution over [0, 1).
# np.random.randn(): Creates an array of specified shape and fills it with random values sampled from a standard normal distribution.
# np.random.randint(): Creates an array of specified shape and fills it with random integers within a given range.
# import numpy as np
# ar = np.random.rand(2, 3)
# an = np.random.randn(2, 2)
# ai = np.random.randint(1, 10, size=(2, 3))  
# print(ar)
# print(an)
# print(ai)


# NumPy provides functions to create specific types of matrices.
# np.eye(): Creates an identity matrix of specified size.
# np.diag(): Constructs a diagonal array.
# np.zeros_like(): Creates an array of zeros with the same shape and type as a given array.
# np.ones_like(): Creates an array of ones with the same shape and type as a given array.
import numpy as np
im = np.eye(3)
da = np.diag([1, 2])
a0 = np.zeros_like(da)
a1 = np.ones_like(da)
print(im)
print(da)
print(a0)
print(a1)