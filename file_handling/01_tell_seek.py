ptr=open("aman786.txt","r")
pos1=ptr.tell()
print(pos1)

res1=ptr.read(6)
print(res1)

pos2=ptr.tell()
print(pos2)

ptr.seek(0)

pos3=ptr.tell()
print(pos3)

res2=ptr.read(11)
print(res2)

pos4=ptr.tell()
print(pos4)
ptr.close()