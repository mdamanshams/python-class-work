# class a:
#     def disp_a(self):
#         print("amar will come to class a")
# class b(a):
#     def disp_b(self):
#         print("aman will come to class b0")
# obj=b()
# obj.disp_a()
# obj.disp_b()


class A:
    def __init__(self):
        self.a="athul"
class B:
    def __init__(self):
        self.b="aman"
        A.__init__(self)
class C:
    def __init__(self):
        self.c="amar"
        B.__init__(self)
obj=C()
print(obj.a)
print(obj.b)
print(obj.c)