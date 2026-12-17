t=(10,20,30,40,50)
print(t)
# t1=t[:2] + (25) + t[2:]  # it will through erro we are adding int in tuple but we have to add tuple for tuple we hwve to give comma to change int into tuple
t1=t[:2] + (25,) + t[2:]
print(t1)
t2=t1[:2] + t1[3:]
print(t2)