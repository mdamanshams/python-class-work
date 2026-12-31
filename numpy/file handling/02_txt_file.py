import numpy as np
a=np.array([10,20,30,40,50])
np.savetxt("data1",a)
print("array is stored in txt file")
res1=np.loadtxt("data1")
print(res1)
print("array is loaded in ram")