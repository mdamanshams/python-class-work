# multi level inheritance
class grandfather:
    def land(self):
        print("5 acers of land")
class father(grandfather):
    def house(self):
        print("duplex")
class child(father):
    def gold(self):
        print("10g of gold")
obj=child()
obj.gold()
obj.house()
obj.land()
