# without global keyword
# a=10
# def fun1():
#     a=100
#     b=200
#     print(a)
#     print(b)
# def fun2():
#
#     a=150
#     b=250
#     print(a)
#     print(b)
# print(a)
# fun1()
# print(a)
# fun2()
# print(a)


a = 10
def fun1():
    global a # global is a keyword use to modify the global variable
    a = 100
    b = 200
    print(a)
    print(b)

def fun2():
    global a
    a = 150
    b = 250
    print(a)
    print(b)

print(a)
fun1()
print(a)
fun2()
print(a)