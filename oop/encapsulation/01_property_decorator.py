class person:
    def __init__(self):
        self.__name=""
    @property
    def dataaccess(self):
        return self.__name
    @dataaccess.setter
    def dataaccess(self,val):
        self.__name=val
p1=person()
p1.dataaccess="amar"
res=p1.dataaccess
print(res)