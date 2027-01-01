class car:
    def __init__(self):
        self.__name=""
    @property
    def dataaccess(self):
        return self.__name
    @dataaccess.setter
    def dataaccess(self,val):
        self.__name=val
p1=car()
p1.dataaccess="BMW"
res=p1.dataaccess
print(res)