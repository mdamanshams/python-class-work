#achiving deep copy in nested list
import copy
l=[10,20,["saloni","shweta"],30]
print(l)
l1=copy.deepcopy(l)
print(l)
print(l1)
l[2][0]="simran"
print(l)
print(l1)