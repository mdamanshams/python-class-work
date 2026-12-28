# list vs numpy array
# list
# l1=[10,20,30,40,50]
# l2=l1
# l3=l1[1:4]
# print(l1)
# print(l2)
# print(l3)
# print(id(l1))
# print(id(l2))
# print(id(l3))
# l1[2]=300
# print(l1)
# print(l2)
# print(l3)


#numpy array
import numpy as np
l=[10,20,30,40,50]
a=np.array(l)
b=a
c=a[1:4]
print(a)
print(b)
print(c)
print(id(a))
print(id(b))
print(id(c))
a[2]=300
print(a)
print(b)
print(c)