import numpy as np
l=[
    [10,20,30],
    [40,50,60],
    [70,80,90],
    [100,110,120]
]
a=np.array(l)
print("1st")
print(a)
print("2nd")
print(a[ : ,1:])

print("3rd")
print(a[1: , :2])
print("4th")
print(a[ : , :2])
print("5th")
print(a[:,2])
print("6th")
print(a[:3,:2])
print("7th")
print(a[:2,1])
print("8th")
print(a[2,:])
print("9th")
print(a[2])
print("10th")
print(a[:1,:2])
print("11th")
print(a[:,0])
print("12th")
print(a[...,2])
print("13th")
print(a[1,...])