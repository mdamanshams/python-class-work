class vehical:
    def start(self):
        print("vehicle is started")
class car(vehical):
    def drive(self):
        print("uber")
class bike(vehical):
    def ride(self):
        print("rapido")
c1=car()
c1.start()
c1.drive()

b1=bike()
b1.start()
b1.ride()
print(bike.__mro__)