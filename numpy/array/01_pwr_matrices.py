import numpy as np
l=[
    [1,2],[3,4]
]
a=np.array(l)
print("square")
res1=np.linalg.matrix_power(a,2)
print(res1)
print("cube")
res2=np.linalg.matrix_power(a,3)
print(res2)
print("power 0")
res3=np.linalg.matrix_power(a,0)
print(res3)
print("inverse i.e -1")
res4=np.linalg.matrix_power(a,-1)
print(res4)
