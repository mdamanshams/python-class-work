import numpy as np
emp_details=[
    (101,28,12345),
    (99,32,12300),
    (108,43,45000)
]
user_type=[
    ("emp_id",'int'),
    ("emp_age",'int'),
    ("emp_sal",'int')
]
a=np.array(emp_details,dtype=user_type)
print(a)
for i in a:
    print(i)

print("above data is before sorting")
print("below data is after sorting")
b=np.sort(a,order="emp_sal")
for i in b:
    print(i)
#
#
# a=np.array(emp_details,dtype=user_type)
# print(a)
# for i in a:
#     print(i)
#
# print("above data is before sorting")
# print("below data is after sorting")
# b=np.sort(a,order="emp_id")
# for i in b:
#     print(i)
