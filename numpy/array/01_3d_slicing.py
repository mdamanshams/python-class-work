import numpy as np
l=[
    [
        [10,20,30],[40,50,60],[70,80,90]
    ],
    [
        [11,22,33],[44,55,66],[77,88,99]
    ],
    [
        [1,2,3],[4,5,6],[7,8,9]
    ]
]
a=np.array(l)
print("list into array")
print(l)
print("indexing ")
print(a[0][0][0])
print("indexing ")
print(a[1][2][2])
print("slicing starts from here")
print("1st output")
print(a[:2,1:,1:])
print("2nd output")
print(a[:2,2,2])
print("3rd output")
print(a[1:,:2,1:])
print("4th output")
print(a[2,:2,:])
# print(a[2,:2])
print("5th output")
print(a[1:,1:,1:])
print("6th output")
print(a[0:,:,:1])
print("7th output")
print(a[...,2])
