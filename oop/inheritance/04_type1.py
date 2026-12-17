# single level inheritance
class parent:
    def __init__(self):
        self.a=10
class child:
    def __init__(self):
        self.b=20
        # parent.__init__(self)
        super().__init__()  # constructor chaining
obj=child()
print(obj.b)
print(obj.a)