from math import pi
#a=10 # global scope
def outer():
    #a=15  # enclosed scope
    def inner():
        #a=20 # #local scope  (pi=20)
        # print(a)
        print(pi)
    inner()
outer()