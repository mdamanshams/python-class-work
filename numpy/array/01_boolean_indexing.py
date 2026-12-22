import numpy as np
l=[10,20,80,40,100,65,72,5,110]
a=np.array(l)
print(a)
print(a[a>40])
print(a[a<40])
print(a[np.logical_and(a>40,a<100)])
print(a[(a>40)&(a<100)])