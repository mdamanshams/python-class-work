def fun1(): #frist clss function
    print("inside fun1")
def fun2(ptr): # higher order function
    print("entering fun2")
    ptr()
    print("leaving fun2")
fun1()
fun2(fun1)