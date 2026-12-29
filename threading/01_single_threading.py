import time
class demo:
    def printnames(self):
        l=["aman","amar","shahil"]
        for i in l:
            print(l)
            time.sleep(3)
    def printnumber(self):
        for i in range(10):
            print(i)
            time.sleep(2)
    def add(self):
        a=10
        b=20
        c=a+b
        print(c)
d1=demo()
d1.printnames()
d1.printnumber()
d1.add()