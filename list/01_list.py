# l=[]
# for i in range(1,6):
#     num = int(input("enter list : "))
#     l.append(i)
#     #l.insert(i,num)
# print(l)
# for i in  l:
#     print(i)


l=[]
i=0
while i<=4:
    num = int(input("enter list : "))
    #l.append(num)
    l.insert(i,num)
    i+=1
print(l)
i=0
while i<=4:
    print(l[i])
    i=i+1