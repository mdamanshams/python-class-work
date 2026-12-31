class charger:
    def __init__(self,name):
        self.cname=name
    def getcharger(self):
        print("get a good charger")
class mobile:
    def __init__(self,name):
        self.mname=name
        self.c=""
    def hasmobile(self,p):
        self.c=p
m1=mobile("nokia")
c1=charger("ctype")
#creating has a relation
m1.hasmobile(c1)
print(m1.c.cname)
m1.c.getcharger()
del m1
# after deleting main object we will not get i.e the prove of aggregation
print(c1.cname)
c1.getcharger()
print(m1.c.cname)  # here we will get error because we have deleted the main object
