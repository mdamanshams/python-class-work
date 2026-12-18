class company:
    def login(self):
        print("logged in.......")
class developer(company):
    def coding(self):
        print("developing the application")
class tester(company):
    def test(self):
        print("testing application")
d1=developer()
d1.login()
d1.coding()

t1=tester()
t1.login()
t1.test()