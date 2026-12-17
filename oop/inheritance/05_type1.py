class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def sound(self):
        print("bow bow")
obj=dog()
obj.eat()
obj.sound()
