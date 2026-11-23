str1=input("Enter a sentence : ")
str2=str1.split()
str3=""
for i in str2:
   # str3=i+str3
    str3=i+" "+str3
print(str3)