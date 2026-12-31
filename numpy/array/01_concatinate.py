import numpy as np
#1-D
# a1=np.array([10,20,30])
# a2=np.array([40,50,60])
# res=np.concatenate((a1,a2))
# print(res)

#2-D
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])
res1=np.concatenate((a,b))
print(res1)

res2=np.concatenate((a,b),axis=0)
print(res2)

res3=np.concatenate((a,b),1)

# instead of axis we can use  1 vstack 2 hstack
res4=np.vstack((a,b))
print(res4)
res5=np.hstack((a,b))
print(res5)