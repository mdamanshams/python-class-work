import numpy as np
l=[[5,17,8],[18,7,32],[105,101,108]]
a=np.array(l)
print(a)
print(a.min())
print(a.max())
print(a.sum())
print(a.mean())
print(a.std())
print(a.min(axis=0))
print(a.max(axis=0))
print(a.min(axis=1))
print(a.max(axis=1))
