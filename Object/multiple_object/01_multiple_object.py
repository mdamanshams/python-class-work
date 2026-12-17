class student:
    def __init__(self, name,age,usn):
        self.sname = name
        self.sage = age
        self.susn = usn
s1=student("peter",22,123)
s2=student("mutthu",26,723)
print(s1.sname,s1.sage,s1.susn)
print(s2.sname,s2.sage,s2.susn)
print(s1.sage)
print(s2.sname)
print(s1.susn)
print(s2.susn)