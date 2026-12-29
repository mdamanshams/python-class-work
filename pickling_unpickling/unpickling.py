import pickle
class employee:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def display(self):
        print(self.name)
        print(self.age)
f=open("aman786.txt","rb")
e=pickle.load(f)
print("object is retived")
e.display()
f.close()