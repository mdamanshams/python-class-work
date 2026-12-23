# name=input("enter a name: ")
# with open("aman786.txt","a") as ptr:
#     ptr.write(name+"\n")

name=input("enter a name: ")
with open("aman786.txt","w")as ptr:
    ptr.write(name+"\n")
    ptr.close()

# with open("aman786.txt","a")as ptr:
#     for i in range(5):
#         name=input("enter a name: ")
#         ptr.write(name+"\n")
#     ptr.close()
#
# with open("car3.jpg","rb") as ptr:
#     data=ptr.read(70000)
#     print(data)
#
#
# with open("newcar.jpg","wb")as ptr1:
#     ptr1.write(data)
#     ptr1.close()