# emp_id=[101,102,103,104]
# names=["athul","shahil","amar","rickson"]
# res=dict(zip(emp_id,names))
# print(res)

# emp_id=[101,102,103,104]
# names=["athul","shahil","amar","rickson"]
# res=dict(zip(emp_id,names))
# print(res)
# sal=[8000,1200,12345,123456]
# addr=["btm","kormangla","hsr","jp nagar"]
# res1=dict(zip(emp_id,names,sal,addr)) # we can not pass more then 2 list it should be exactly 2


emp_id=[101,102,103,104]
names=["athul","shahil","amar","rickson"]
sal=[8000,1200,12345,123456]
addr=["btm","kormangla","hsr","jp nagar"]
#info=list(zip(names,sal,addr))
#res1=dict(zip(emp_id,info))
#print(res1)
res2=dict(zip(emp_id,zip(names,sal,addr)))
print(res2)