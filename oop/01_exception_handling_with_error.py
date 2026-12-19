try:
    a=int(input("enter num1 "))
    b=int(input("enter num2"))
    res=a/b
    print(res)
except ValueError as e:
    print("value error")
except ZeroDivisionError as e:
    print("zero division error")
except Exception as e:
    print("other error")
