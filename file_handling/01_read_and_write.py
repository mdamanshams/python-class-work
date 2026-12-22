# name=input("enter a name: ")
# ptr=open("aman786.txt","w")
# ptr.write(name+"\n")
# ptr.close()

name=input("enter a name: ")
ptr=open("aman786.txt","a")
ptr.write(name+"\n")
ptr.close()