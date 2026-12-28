class car:
    def start(self):
        print("car is started")
    def stop(self):
        print("car stopped")
class bike:
    def start(self):
        print("bike is started")
    def stop(self):
        print("bike stopped")
c1=car()
b1=bike()
def allowviechal(ref):
    ref.start()
    ref.stop()
allowviechal(c1)
allowviechal(b1)