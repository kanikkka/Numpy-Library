import numpy as np
arr_1d=np.array([1,2,3,4,5])
print("1d array",arr_1d)

arr_2d=np.array([[1,2,3],[4,5,6]])   #similar hona chiaye
print("2d array",arr_2d) #upar bhi ek array the toh niche bhi ek h array k andr dono array hone chaiye

#list vs numpy array

py_list=[1,2,3]
print("python list multiplication",py_list*2)  #ye array h double ho jyge 

np_array=np.array([1,2,3])
print("array multiplication",np_array*2)  #its become 2 time 

import time

start=time.time()
py_list=[i*2 for i in range(100000)]
print("list operation time",time.time()-start)

start=time.time()
np_array=np.arange(100000)*2
print("array operation",time.time()-start)

#creating array from strach

zeros=np.zeros((3,4))
print("zeroes array",zeros)

ones=np.ones((3,4))
print("ones array",ones)

full=np.full((2,2),7)
print("print array",full)

random=np.random.random((2,3))
print("print random",random)

sequence=np.arange(0,10,2)
print("sequnec array",sequence)

#vector,matrix and tensor

vector=np.array([1,2,3,4,5])
print(vector)

matrix=np.array([[1,2,3],
                 [4,5,6]])

print("matrix is",matrix)

tensor=np.array([[[1,2],[3,4]],  #multi dimension array
                 [[5,6],[7,8]]])

print("tensor is",tensor)

#properties of an array

arr=np.array([[1,2,3],
              [4,5,6]])   #only similar data type

print("shape of arrray",arr.shape)
print("dimension of arrray",arr.ndim)
print("size of arrray",arr.size)
print("datatype of arrray",arr.dtype)

#array reshaping

arr=np.arange(12)
print("original array",arr)

reshaped=arr.reshape((3,4))
print("reshape array",reshaped)

flattened=reshaped.flatten()
print("flatten array",flattened)

raveled=reshaped.ravel()   #return view instead of copy (original array is returing)
print("raveld array",raveled)

#transpose matrics
transpose=reshaped.T
print("transpose array",transpose)











