import numpy as np;

a=np.array([[1,2,3]  #it always take one array
           ,[4,5,6]])
print(a.size)
print(a.shape)

#array fundamentals
a=np.array([1,2,3,4,5,6,7])
print(a)
#we can acess single element of array also
print(a[4])  #indexcing always start from 0
# we can also use slicing in array
print(a[2:6])  #in list a new list is created after slicing but in array its a view
#array return view and list return copies

#two dimensional array also exits
a=np.array([[1,2,3],
            [4,5,6],
            [7,8,9]])
print(a)

#array attributes
print(a.ndim)

