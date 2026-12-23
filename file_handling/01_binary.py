# ptr=open("car3.jpg","rb")
# data=ptr.read()
# print(data)
# ptr.close()


ptr=open("car3.jpg","rb")
data=ptr.read(70000)
print(data)
ptr.close()

ptr1=open("newcar.jpg","wb")
ptr1.write(data)
ptr1.close()
