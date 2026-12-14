# 2. numpy.fromiter(): creates a one-dimensional array from an iterable object.

# import numpy as np
# text = 'Hello World'
# arr = np.fromiter(text, dtype='U2')
# print(arr)

# import numpy as np
# unicode = [70, 71,  72, 73, 74]
# array = np.fromiter(unicode, dtype='U1')
# array1 = np.fromiter(unicode, dtype='U2')
# print(array)
# print(array1)

# import numpy as np
# iterable = (x*x for x in range(5))
# a = np.fromiter(iterable, dtype=float)
# print(a)

# import numpy as np
# iterable = (x**3 for x in range(5))
# a = np.fromiter(iterable, dtype=np.int32)
# print(a)


# 3.numpy.arange(): returns evenly spaced values within a specified range.
# import numpy as np
# arr = np.arange(1, 20, 2, dtype=np.float32)
# print(arr)

# sequence = np.arange(0, 20, 3)
# filtered = sequence[sequence > 10]
# print(filtered)

# s1 = np.arange(0, 10, 1)
# print(s1)


# 4. numpy.ones(): creates an array filled with ones.
# import numpy as np
# arr = np.ones((3, 4), dtype=np.int32)
# print(arr)
# arr = np.ones(5)
# print(arr)
# arr = np.ones((2, 2, 3))
# print(arr)


# 5. numpy.zeros(): creates an array filled with zeros.
# import numpy as np
# arr = np.zeros((2, 2, 3))
# print(arr)
# arr = np.zeros((2, 3), dtype=int)
# print(arr)


# numpy.full(shape, fill_value, dtype = None, order = 'C') : Return a new array with the same shape and type as a given array filled with a fill_value.
# Python Programming illustrating
# numpy.full method

import numpy as geek

a = geek.full([2, 2], 67, dtype = int)
print("\nMatrix a : \n", a)

c = geek.full([3, 3], 10.1)
print("\nMatrix c : \n", c)