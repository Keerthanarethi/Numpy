#                          Different Ways of Creating Numpy Array
# 1. numpy.array(): creates a NumPy array from Python sequences such as lists or tuples.

# import numpy as np
# arr = np.array([1, 2, 3, 4, 3])
# print(arr)

# Elements of array are stored in contiguous memory locations.
# array of integers with the int data type, each element of the array will occupy 4 bytes.
# Array Function : The array() function from Python's array module creates an array with elements of a specified data type. It is used to store homogeneous data.

#                       Operations on Array

# 1. Append() Method : append() method adds a specified value to the end of the array.

# import array
# arr = array.array('i', [1, 2, 3])
# print("The new created array is : ", end = " ")
# for i in range(0, 3):
#     print(arr[i], end=" ")
# print("\r")
# arr.append(4)
# print("The append array is : ", end=" ")
# for i in range(len(arr)):
#     print(arr[i], end=" ")

# Output
# The new created array is : 1 2 3 
# The appended array is : 1 2 3 4 


# 2. Insert() Method : insert() method is used to add a value at a specific index in an array. It takes two arguments, position where the element should be inserted and the value to insert.

# import array
# arr = array.array('i', [1, 2, 3])
# print("The new created array is : ", end=" ")
# for i in range(0, 3):
#     print(arr[i], end=" ")
# arr.insert(2, 5)
# print("\r")
# for i in range(len(arr)):
#     print(arr[i], end=" ")

# Output
# The new created array is :  1 2 3 
# The array after insertion is : 1 2 5 3 


# 3. Pop() Method : pop() method is used to remove and return element at specified index in an array. If no index is given, it removes the last element by default.
# import array
# arr = array.array('i', [1, 2, 3, 1, 2])
# print("The new created array is : ", end = " ")
# for i in range(0, 5):
#     print(arr[i], end = " ")
# print("\r")
# print("The popped element is : ", end=" ")
# print(arr.pop(2))
# print("The array after popping is : ", end=" ")
# for i in range(len(arr)):
#     print(arr[i], end=" ")


# 4. Remove() Method : remove() method is used to delete the first occurrence of a specific value from the array.
# using remove() to remove 1st occurrence of 1 :-  arr.remove(1)


# 5. Index() Method :- index() method is used to find the position of the first occurrence of a given value in the array.
# print ("The index of 1st occurrence of 2 is : ",end="")
# print (arr.index(2))

# 6. Reverse() Method :- reverse() method is used to reverse the elements of an array in place.
# arr.reverse()