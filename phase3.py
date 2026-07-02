import numpy as np
import matplotlib.pyplot as plt
sales=np.array([
    [1,150000,180000,220000,250000],
    [2,120000,140000,160000,190000],
    [3,180000,210000,240000,270000],
    [4,180000,210000,240000,270000],
    [5,360000,185000,205000,230000]
])
print("===Zoamto sales analysis===")
print("shape of data",sales.shape)
print("first three restaurant",sales[0:3])
print("print",sales[:,1:])

#total sales per year
print(np.sum(sales,axis=0))
yearlytotal=np.sum(sales[:,1:],axis=0)
print(yearlytotal)

#minimum sales per restaurant
minsales=np.min(sales[:,1:],axis=1)
print(minsales)

#max sales per year
maxsales=np.max(sales[:,1:],axis=0)
print(maxsales)

#top to bottom always axis is 0
#if we move left to right then axis is 1

#average sales per restaurant
averagesales=np.mean(sales[:,1:],axis=1)
print(averagesales)

cumsum=np.cumsum(sales[:,1:],axis=1)
print(cumsum) #cumulative sales (piche salo k sb sale new m add ho jyge)
# plt.figure(figsize=(10,6))
# plt.plot(np.mean(cumsum,axis=0))
# plt.title("average cumultive sales")
# plt.xlabel("years")
# plt.ylabel("sales")
# plt.grid(True)
# plt.show()

vector1=np.array([1,2,3,4,5])
vector2=np.array([6,7,8,9,10])
print("vector addition",vector1 +vector2)
print("vector multiplication",np.dot(vector1,vector2))
print("multiplication",vector1*vector2)
angle=np.arccos(np.dot(vector1,vector2)/(np.linalg.norm(vector1)*np.linalg.norm(vector2)))
print(angle)

restaurant=np.array(['alu','chawal','cafe'])
upper=np.vectorize(str.upper)
print(upper(restaurant))

monthly=sales[:,1:]
print(monthly)