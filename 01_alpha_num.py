str=input("enter a string : ")
print(str)
# print(str.isalpha()) # it will return true or false
if str.isalpha():
    print("string contains only letters 😊😊😊")
elif str.isdigit():
    print("string contains only digits 😊😊😊")
elif str.isalnum():
    print("string contains alphanumeric characters 😊😊😊")
else:
    print("string contain other character 😊😊😊")