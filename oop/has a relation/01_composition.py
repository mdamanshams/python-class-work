class os:
    def __init__(self):
        self.status=True
        print("os is ready")
        print("os is installing")
    def getos(self):
        print("get good os")
class mobile:
    def __init__(self,name):
        self.mname=name
        self.o=os()
        print("mobile is ready")
        print("with os installed")
m1=mobile("nokia")
print(m1.mname)
print(m1.mname)
print(m1.o.status)
m1.o.getos()
del m1
print(m1.o.status)