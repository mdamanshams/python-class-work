class person:
    def __init__(self,page):
        self.__pages=page
    def setter(self,name):
        self.__pages=name
    def getter(self):
        return self.__pages
p1=person('aman')
n1=p1.getter()
#print(p1.getter)
print(n1)
