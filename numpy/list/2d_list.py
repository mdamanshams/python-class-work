k=11
l=[]
a=[]
for i in range (3):
    for j in range(3):
        a.append(k) #here inserting the value to the sub string
        k+=1 #adding the vale of k
    l.append(a) # inserting the vale to main list
    a=[]  # making the list empty to iterate loop
print(l)
for i in range (len(l)):
    for j in range (len(l[0])):
        print(l[i][j],end=" ")
    print()