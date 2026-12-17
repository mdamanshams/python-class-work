str=input("enter a string : ")
rev=""
for i in str:
    rev=rev+i
print(rev)
if rev==str:
    print("string is palendrome")
else:
    print("string is not palendrome")