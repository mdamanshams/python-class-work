import numpy as np
l=[10,20,30,40,50]
a=np.array(l)
print(a)
print(a.flags)
a[2]=300
print(a)
a.flags["WRITEABLE"]=False
print(a)
print(a.flags)
a[1]=200
print(a)