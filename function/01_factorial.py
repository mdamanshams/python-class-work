num=int(input("Enter a number: "))
def fact(n):
    if n<0:
        return "can not find factorial of negative number"
    elif n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)
print(fact(num))

