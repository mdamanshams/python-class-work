import numpy as np
l=[[1,2,3],[4,5,6]]
a=np.array(l)
print(a)
b=a.flatten()
print(b)
a[0][1]=200
print(a)
print(b)
b[2]=30
print(a)
print(b)
