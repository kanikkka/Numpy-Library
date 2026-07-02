# numpy array operations
import numpy as np

#indexing and slicing
arr=np.array([1,2,3,4,5,6,7,8,9])
print("basic slicing",arr[2:7])
print("with step",arr[1:10:2])
print("negative indexing",arr[-3])

#indexing and slicing on 2d array
arr2d=np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
print("specific element",arr2d[1,2])  #first row second element 
print("entire row",arr2d[1])
print("entire coloumn",arr2d[:,2])

#sorting
unsorted=np.array([3,4,2,1,6,7,9])
print("sorted array",np.sort(unsorted))

arr2dunsorted=np.array([[3,2],
                        [1,2],
                        [5,1]])
print("sorted by coloumn",np.sort(arr2dunsorted,axis=1))

#array flitering
num=np.array([1,2,4,5,6,7,8])
evennumber=num[num%2==0]
print("even number are",evennumber)

#filter with mask
mask=num>5
print("number greater than 5",num[mask])

#fancy indexing vs np.where()
indices=[0,2,4]
print(num[indices])

wherenum=np.where(num>5)
print("np where",num[wherenum])

condition=np.where(num>5,num,num)
print(condition)

#how to add and remove data
number=np.array([1,2,3,4])
number2=np.array([5,6,7,8])
combined=number+number2   #its wrong
print(combined)

combine=np.concatenate((number,number2))
print(combine)

#array compatiblity
arr1=np.array([1,2,3])
arr2=np.array([4,5,6,7])
arr3=np.array([7,8,9])
print("compatiblity",arr1.shape==arr2.shape)

original=np.array([[1,2],[3,4]])
newrow=np.array([[5,6]])
withrow=np.vstack((original,newrow))
print(original)
print(withrow)
newcoloumn=np.array([[7],[8]])
withcoloumn=np.hstack((original,newcoloumn))
print(withcoloumn)

#delete
arrr=np.array([1,2,3,4,5])
delete=np.delete(arrr,2)
print(delete)
