import numpy as np
l=[10,20,30,40,50]
a=np.array(l)
print(l)
b=a
print(a)
print(b)
print(id(a))
print(id(b))

c=a.view()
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
print(np.shares_memory(a,b))