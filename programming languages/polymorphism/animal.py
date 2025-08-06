class Animal:
    def sound(self):
        print("Animal sound")


class Dog(Animal):
    def sound(self):
        print("Bark")


a1 = Animal()
d1 = Dog()
a1.sound()
d1.sound()