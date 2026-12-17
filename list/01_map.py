l=[]
i=0
while i<=4:
    num=int(input("enter a num : "))
    l.insert(i,num)
    i=i+1
print(l)
# def add(num):
#     return num+10
# res=list(map(add,l))
# print("Filtered List : ",res)
res=list(map(lambda num : num+10,l))
print("Filtered List : ",res)