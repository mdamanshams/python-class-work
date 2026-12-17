import numpy as np
l=[[10,20,30],[40,50,60]]
a=np.array(l)
print(a)
b=a.ravel()
print(a)
a[1][1]=500
print(a)
print(b)