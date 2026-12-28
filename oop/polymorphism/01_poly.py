class payment:
    def pay(self):
        print("payment through upi or debit card")
class gpay(payment):
    def pay(self):
        print("payment through upi")
        super().pay()
class phonepe(payment):
    def pay(self):
        print("payment through debit card")
        super().pay()
g1=gpay()
p1=phonepe()
p1.pay()
g1.pay()

#without super
class payment:
    def pay(self):
        print("payment through upi or debit card")
class gpay(payment):
    def pay(self):
        print("payment through upi")
class phonepe(payment):
    def pay(self):
        print("payment through debit card")
g1=gpay()
p1=phonepe()
p1.pay()
g1.pay()