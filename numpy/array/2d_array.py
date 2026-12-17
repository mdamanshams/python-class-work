import numpy as np
l=[[1,2,3],[4,5,6]]
a=np.array(l)
print(l)
print(a)
print(type(l))
print(type(a))
print(a.shape)
print(l[0][1])
print(a[0][1])
print(l[0])
print(a[0])
for rows in a:
    for data in rows:
        print(data,end=" ")
    print()