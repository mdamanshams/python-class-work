import copy
customer={
    "name":"amar",
    "age": 60,
    "phnum":{
        "mob": 7430,
        "land": 6430
    }
}
print(customer)
c1=customer   # shallow copy
c2=customer.copy()  # deep copy
c3=copy.deepcopy(customer)  # deep copy nested
customer["age"]=70
customer["phnum"]["land"]=5812
print(c1)
print(c2)
print(c3)
