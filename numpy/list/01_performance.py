import time
l=[i for i in range(1000)]
start_time=time.perf_counter()
res=l*3
end_time=time.perf_counter()
ans=end_time-start_time
print(ans)


import numpy as np
# l=[0,0,0,0,0]
a=np.array(l)
start_time=time.perf_counter()
res1=a*3
end_time=time.perf_counter()
ans1=end_time-start_time
print(ans1)