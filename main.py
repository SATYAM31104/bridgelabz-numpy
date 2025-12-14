import numpy as np

# vector = np.array([1,2,3,4,5,6])
# matrix = np.array([[1,2],[4,5]])
# new_vector = np.append(vector,[40,69])
# print(new_vector)
# print(matrix)

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# print(arr[2])
# arr[2] = 28
# print(arr)
# print(arr[::2])

# matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# print(matrix)
# print(matrix[1,2])

# arr = np.array([[1,2,3],[4,5,6]])
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)

# zeros = np.zeros(5)
# zerosE = np.zeros((3,2))
# print(zeros)
# print(zerosE)
# print("---------------------")
# ones = np.ones(5)
# onesE = np.ones((3,2))
# print(ones)
# print(onesE)
# print("---------------------")
# empty=np.empty((2,5))
# empty2=np.empty(4)
# print(empty)
# print(empty2)
# print("---------------------")

# print(np.arange(10))
# print(np.arange(0,20,2))
# // linspace doubt 

# arr = np.array([3,2,10,1,0])
# print(np.sort(arr)) #sorted in place that means the orignal array is sorted too
# print(arr)
# print("---------------------")
# a = np.array([1, 2, 3, 4])
# b = np.array([7,8,9,0])
# c = np.concatenate((a,b))
# print(c)
# print("---------------------")
# arr1 = np.arange(27)
# print(arr1)

# arr1 = arr1.reshape(1,9,3)
# print(arr1)
# print("---------------------")

# print(arr1.reshape(27))

# arr = np.arange(3)
# print(arr)
# arr = arr[np.newaxis, :] #makes it in row format
# arr = arr[:,np.newaxis] #makes it in col format
# print(arr)
# print(arr.shape)

arr = np.arange(20)
# expanded = np.expand_dims(arr, axis=1)
# print(expanded)
print("---------------------")
# print(arr[0])
# print(arr[-1])
# print(arr[3:5])
# print(arr[:6])

print (arr[(arr > 10) & (arr % 2 == 0)])

