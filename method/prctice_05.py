class door:
    def __init__(self):
        self.brand="italiana"
    @staticmethod
    def price():
        a=10
        b=20
        c=a+b
        print(c)
d=door()
print(d.brand)
door.price()