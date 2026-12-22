class A:
    def disp_A(self):
        print("inside class A")
class B:
    def disp_B(self):
        print("inside class B")
class C(A,B):
    def disp_C(self):
        print("inside class C")
c1=C()
c1.disp_C()
c1.disp_A()
c1.disp_B()

