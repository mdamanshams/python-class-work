import numpy as np
l1=[
    [6,2,-5],[3,3,-2],[7,5,-3]
]
l2=[
    [13],[13],[26]
]
a=np.array(l1)
b=np.array(l2)
res=np.linalg.solve(a,b)
print(res)