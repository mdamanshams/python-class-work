# class animal:
#     def sound(self):
#         print("animal sound")
# class cat:
#     def sound(self):
#         print("meow meow")
# c1=cat()
# c1.sound()

# now calling the parent class also using method chaining

class animal:
    def sound(self):
        print("animal sound")
class cat(animal):
    def sound(self):
        print("meow meow")
        # animal.sound(self)
        super().sound()
c1=cat()
c1.sound()