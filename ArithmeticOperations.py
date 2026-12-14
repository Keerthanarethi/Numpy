import numpy as np

a = np.array([5, 72, 13, 100])
b = np.array([2, 5, 10, 30])
res = np.add(a, b)
print(res)
res = np.subtract(a, b)
print(res)
res = np.multiply(a, b)
print(res)
res = np.divide(a, b)
print(res)
res = np.power(a, b)
print(res)
res = np.mod(a, b)
print(res)

# sum(): Computes the sum of array elements over a given axis.
arr = np.array([5, 10, 15])
print(np.sum(arr))
arr = np.array([20, 2, 0.2, 10, 4])
print(np.sum(arr))
print(np.sum(arr, dtype=np.int32))
print(np.sum(arr, dtype=np.float32))

# mean(): Computes the arithmetic mean along the specified axis.
a = [10, 20, 30, 40]
r = np.mean(a)
print(r)

# axis=0 computes the mean of each column, while axis=1 computes the mean of each row.
arr = [[14, 17, 12],
       [15,  6, 27],
       [23,  2, 54]]

print(np.mean(arr))           
print(np.mean(arr, axis=0))   
print(np.mean(arr, axis=1))


# np.maximum(): Computes the element-wise maximum of two arrays.
a = 10
b = 21
print(np.maximum(a, b))

a1 = np.array([2, 8, 125])
b1 = np.array([3, 3, 15])
print(np.maximum(a1, b1))

a2 = np.array([np.nan, 0, np.nan])
b2 = np.array([np.nan, np.nan, 0])
print(np.maximum(a2, b2))

a3 = np.array([[1, 4, 7], [2, 5, 8]])
b3 = np.array([3, 3, 3])
print(np.maximum(a3, b3))

# np.minimum(): Computes the element-wise minimum of two arrays.
a = 10
b = 21
print(np.minimum(a, b))