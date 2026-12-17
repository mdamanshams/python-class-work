def outer():
    print("inside outer")
    def inner():
        print("inside inner")
    inner() #here we are calling inner or nested function
outer()
# inner()   it will give error because we cannot call inner function outside the class or in this case outer function