# l=[[1,2,3],[4,5,6],[7,8,9]]
# #l1=reversed(l)
# for row in l1:
#     for data in row:
#         print(data, end=" ")
#     print()

# using normal python
# l=[[1,2,3],[4,5,6],[7,8,9]]
# for i in range(len(l)):
#     for j in range(len(l[0])):
#         print(l[j][i] , end=" ")
#     print()


#using numpy
import numpy as np
l=[[1,2,3],[4,5,6],[7,8,9]]
a=np.array(l)
b=a.T #transpose
print(b)
c=a.swapaxes(0,1)
print(c)
