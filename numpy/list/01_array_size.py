#in python
# import sys
# cube=[i**3 for i in range(100)]
# memoryallcated=sys.getsizeof(cube)*len(cube)
# print(memoryallcated)


# in numpy

import numpy as np
l=range(100)
a=np.array(l)
cube=a**3
memoryallcated=cube.itemsize*cube.size
print(memoryallcated)