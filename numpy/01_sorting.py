import numpy as np
l=[[7,-8,100],[189,11,3],[53,125,1]]
a1=np.array(l)
a2=np.sort(a1)
print(a2)
a3=np.sort(a1,axis=1)
print(a3)
a4=np.sort(a1,axis=0)
print(a4)
a5=np.sort(a1,axis=0,kind="mergsort")
print(a5)
a6=np.sort(a1,axis=0,kind="quicksort")
print(a6)