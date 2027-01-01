class bike:
    def __init__(self):
        self.brand="JAWA"
    def __start(self):
        print("bike is started")
    def disp(self):
        self.__start()
b1=bike()
b1.disp()