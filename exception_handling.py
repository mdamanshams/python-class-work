# a=int(input("enter a num"))
# b=int(input("num2"))
# print(a/b)

a=int(input("enter a num"))
b=int(input("num2"))
try:
    print(a/b)
except Exception as e:
    print("error occured")