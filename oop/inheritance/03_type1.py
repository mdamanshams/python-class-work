# single level inheritance
class parent:
    def __init__(self):
        self.a=10
class child:
    def __init__(self):
        self.b=20
obj=child()
print(obj.b)
print(obj.a)