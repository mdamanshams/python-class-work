ptr=open("aman786.txt","a")
for i in range(5):
    name=input("enter a name: ")
    ptr.write(name+"\n")
ptr.close()