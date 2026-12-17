# single level inheritance
class a:
    def disp_a(self):
        print("inside class A")
class b(a):
    def disp_b(self):
        print("inside class b")
obj=b()
obj.disp_a()
obj.disp_b()



