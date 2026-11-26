#no parameter with no return value
def add():
        a=10
        b=20
        c=a+b
        print(c)
add()

#no parameter with return value
def add():
        a=10
        b=20
        c=a+b
        return c
res=add()
print(res)


#with parameter with no return value
def add(a,b):
        c=a+b
        print(c)
x=10
y=20
add(x,y)
#add(10,20) aise bhi likh sakte hai


# with parameter with return value
def add(a,b):
        c=a+b
        return c
res=add(10,20)
print(res)