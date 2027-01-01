class person:
    def __init__(self):
        self.a="aman"
    def display(self):
        print("inside diplay1")
    def display(self):
        print("inside display 2")
p1=person()
print(p1.a)
p1.display()
p1.display()
