import numpy as np

# a = np.array([3,6,9,12])
# print(a*3)

# a = np.array([[1,2],[3,4]],'complex')
# print(a)
# print(type(a))

# a = np.array( [[ 1, 2, 3, 4],[ 5, 6, 7,8],[9,10,11,12]])
# print(a)
# print(a.ndim)
# print ("Shape of a is", a.shape)
# print ("Size of a is", a.size)

# a = np.empty([2,3],dtype=int)
# a = np.zeros([2,3])
# print(a)

# zeros_array = np.zeros([2,2], dtype = int)
# print ("Array zeros is:", zeros_array)
# ones_array = np.ones([2,2], dtype = int)
# print ("Array ones is :", ones_array)
# #copying content from ones_array to zeros
# np.copyto(zeros_array,ones_array)
# print ("New zeros array :", zeros_array)

# a = np.array([[1,2],[3,4]])
# print ("array a is :", a)
# #changing the shape of array from 2D to 1D
# print ("reshape array a is:",np.reshape(a,4))

# a = np.array([[1,2],[3,4]])
# print ("array a is :", a)
# #transposing array a using array.T
# print ("transposed array a is:", a.T)


# a = np.array([[1, 2], [3, 4]])
# b = np.array([[5, 6]])
# #joining a and b vertically
# print ("concatenated array vertically:", np.concatenate((a, b), axis=0))
# #joining a and b horizontally
# print ("concatenated array horizontally:", np.concatenate((a, b), axis=None))

# a = np.arange(12)
# print (a)
# #splitting array a into 4 equal parts
# print ("sub-parts of array a:", np.split(a, 4))


# a = np.array([[1,2,3],[1,2,3]])
# print ("array a is :", a)
# #inserting elements along the y axis at index 1
# print ("array a after insertion:", np.insert(a,1,5, axis = 1))

# a = np.array([[1,2,3],[4,5,6]])
# print ("array a is :", a)
#deleting elements
# print ("after deletion:", np.delete(a,[0],axis = 0))

# a = np.array([1.0,5.55, 123, 0.567, 24.51])
# print (np.rint(a))
# print(np.around(a))
# print( np.around(a, decimals = 1))
# print (np.around(a, decimals = -1))
# print(np.sum(a))
# print(np.mean(a))
# print(np.average(a))
# print(np.max(a))
# print(np.min(a))

from numpy import random
# a = random.randint(10)
# b= random.randint(50)
# print(a)
# print(b)

# a = random.rand()
# b= random.rand(5)
# print(a)
# print(b)


# a = random.randint(10, size=(3,3))
# b= random.randint(50, size=(5,5))
# print(a)
# print(b)

# a = random.choice([8, 10, 16])
# b= random.choice([80, 100, 160,1100])
# print(a)
# print(b)

# a = random.choice([8, 10, 16],size=(3, 2))
# b= random.choice([80, 100, 160,1100],size=(5, 2))
# print(a)
# print(b)

# a = np.array([1,2,3,4,5])
# np.save("file.npy",a)

b = np.load('file.npy')
print (b )