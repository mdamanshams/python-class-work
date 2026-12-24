class A:
    def sam(self,a):
        print(a)
    def sam(self,a,b):
        print(a,b)
    def sam(self,a,b,c):
        print(a,b,c)
ob=A()
# ob.sam(10) #here it will give error because it will take updated method in this case sam(self,a,b,c)is the updated
ob.sam(10,20,30)

