s=set()
i=0
while i<=4:
    num=int(input("enter a num: "))
    s.add(num)
    i=i+1
print(s)
s.update([60,70])
print(s)
s.discard(50)
print(s)