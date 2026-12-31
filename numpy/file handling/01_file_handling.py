import numpy as np
l=[10,20,30,40,50]
a=np.array(l)
np.save("data",a)
print("array is stored in HD")
 #load array to ram
res=np.load("data.npy")
print(res)
print("aray is loaded to ram")
