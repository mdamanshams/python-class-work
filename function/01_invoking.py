def fun1():
    print("inside fun1")
def fun2():
    print("inside fun2")
ptr1=fun1 #ptr=pointer and here we are storing the address of function in pointer and after that we will call the function
ptr2=fun2
ptr1()
ptr2()