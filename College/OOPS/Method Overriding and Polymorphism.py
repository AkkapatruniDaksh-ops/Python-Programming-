# 1. Method Overriding

class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")


print("Method Overriding:")

d = Dog()
c = Cat()

d.sound()
c.sound()


# 2. Polymorphism

class Bird:
    def fly(self):
        print("Birds can fly")

class Airplane:
    def fly(self):
        print("Airplanes can fly")

def flying(obj):
    obj.fly()


print("\nPolymorphism:")

b = Bird()
a = Airplane()

flying(b)
flying(a)