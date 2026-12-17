str1=input("enter string : ")
str2=""
for i in str1:
    if i in str2:
        pass
    else:
        str2+=i
print(str2)