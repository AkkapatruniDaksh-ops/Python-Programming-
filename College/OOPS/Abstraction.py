from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

    def display(self):
        print("This is an animal")


# Child class 1
class Dog(Animal):

    def sound(self):
        print("Dog barks")


# Child class 2
class Cat(Animal):

    def sound(self):
        print("Cat meows")


# Creating objects
d = Dog()
c = Cat()

print("Dog:")
d.display()
d.sound()

print("\nCat:")
c.display()
c.sound()