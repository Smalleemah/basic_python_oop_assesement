class Animal:
    def make_sound(self):
        print("Some generic sound")


class Dog(Animal):
    def make_sound(self):
        print("Bark!")


animal = Animal()
dog = Dog()

animal.make_sound()
dog.make_sound()
