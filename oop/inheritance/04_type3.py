# scenario 1
# class A:
#     def __init__(self):
#         self.a=10
# class B:
#     pass
# class C(A,B):
#     pass
# c1=C()
# print(c1.a)

# scenario 2
# class A:
#     pass
# class B:
#     def __init__(self):
#         self.a=100
# class C(A,B):
#     pass
# c1=C()
# print(c1.a)

# scenario 3
# class A:
#     def __init__(self):
#         self.a=10
# class B:
#     def __init__(self):
#         self.b=100
# class C(A,B):
#     def __init__(self):
#         self.x=1000
#         # A.__init__(self)
#         # B.__init__(self)
# c1=C()
# print(c1.x)
# print(c1.b)
# print(c1.a)

# class A:
#     def __init__(self):
#         self.a=10
# class B:
#     def __init__(self):
#         self.b=100
# class C(A,B):
#     def __init__(self):
#         self.x=1000
#         A.__init__(self)
#         B.__init__(self)
# c1=C()
# print(c1.x)
# print(c1.b)
# print(c1.a)

# using
class A:
    def __init__(self):
        self.a=10
        super().__init__()
class B:
    def __init__(self):
        self.b=100
        # super().__init__()
class C(A,B):
    def __init__(self):
        self.x=1000
        super().__init__()
c1=C()
print(c1.x)
print(c1.b)
print(c1.a)
print(C.mro())
print(C.__mro__)



