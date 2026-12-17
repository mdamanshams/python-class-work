class Student:
    def __init__(self,name,age,usn):
        self.name=name
        self.age=age
        self.usn=usn
    def details(self):
        print(self.name)
        print(self.age)
        print(self.usn)
s1=Student("Aman",23,"Bihar")
s1.details()
s2=Student("Amar",24,"MP")
s2.details()
s3=Student("Athul",24,"Kerala")
s3.details()