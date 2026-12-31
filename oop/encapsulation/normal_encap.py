class car:
    def __init__(self):
        self.__brand=""
    def getter(self):
        return self.__brand
    def setter(self,val):
        self.__brand=val
c1=car()
c1.setter("bmw")
res=c1.getter()
print(res)
