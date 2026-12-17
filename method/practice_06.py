class trolly:
    def __init__(self):
        self.name="dhanno"
    @classmethod
    def price(cls):
        a=int(input("enter price of trolly : "))
        b=int(input("enter profit on trolly : "))
        c=a*b
        print("final price : ",c)
t=trolly()
print(t.name)
trolly.price()