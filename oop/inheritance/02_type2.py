class A:
    def __init__(self):
        self.a=10
class B:
    def __init__(self):
        self.b=20
        A.__init__(self)
class C:
    def __init__(self):
        self.c=30
        B.__init__(self)
obj=C()
print(obj.a)
print(obj.b)
print(obj.c)