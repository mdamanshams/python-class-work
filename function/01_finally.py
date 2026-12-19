def fun1():
    print("entering fun 1")
    try:
        fun2()
    except Exception as e:
        print("error occured in fun 1")
    print("leaving fun 1")
def fun2():
    print("entering fun 2")
    try:
        res=10/0
        print(res)
    except Exception as e:
        print("error occured in fun 2")
        raise e
    finally:
        print("leaving fun 2")
print("pgm started")
fun1()
print("pgm ended")