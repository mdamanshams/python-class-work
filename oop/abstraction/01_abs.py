from abc import ABC,abstractmethod
class cal(ABC):
    @abstractmethod
    def add(self,a,b):
        pass

    @abstractmethod
    def sub(self, a, b):
        pass

    @abstractmethod
    def mul(self, a, b):
        pass

    @abstractmethod
    def div(self, a, b):
        pass
class Ba_cal(cal):
    def add(self,a,b):
        print(a+b)

    def sub(self,a,b):
        print(a-b)

    def mul(self,a,b):
        print(a*b)

    def div(self,a,b):
        print(a/b)

ob=Ba_cal()
ob.add(10,20)
ob.sub(12,13)
ob.mul(7,7)
ob.div(12,12)