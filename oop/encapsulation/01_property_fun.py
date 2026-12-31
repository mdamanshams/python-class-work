class car:
    def __init__(self):
        self.__brand=""
    def getter(self):
        return self.__brand
    def setter(self,val):
        self.__brand=val
    getset=property(getter,setter)
c1=car()
c1.getset="audi"
res=c1.getset
print(res)