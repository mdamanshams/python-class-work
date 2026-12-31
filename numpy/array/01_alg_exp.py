import numpy as np
l1=[
    [3,1],[1,2]
]
l2=[
    [9],[8]
]
a=np.array(l1)
b=np.array(l2)
res=np.linalg.solve(a,b)
print(res)