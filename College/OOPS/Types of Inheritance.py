# 1. Single Inheritance
print("1. Single Inheritance")

class Parent:
    def display_parent(self):
        print("This is Parent class")

class Child(Parent):
    def display_child(self):
        print("This is Child class")

obj = Child()
obj.display_parent()
obj.display_child()


# 2. Multiple Inheritance
print("\n2. Multiple Inheritance")

class Father:
    def father(self):
        print("This is Father class")

class Mother:
    def mother(self):
        print("This is Mother class")

class Son(Father, Mother):
    def son(self):
        print("This is Son class")

obj = Son()
obj.father()
obj.mother()
obj.son()


# 3. Multilevel Inheritance
print("\n3. Multilevel Inheritance")

class Grandparent:
    def grandparent(self):
        print("This is Grandparent class")

class Parent2(Grandparent):
    def parent(self):
        print("This is Parent class")

class Child2(Parent2):
    def child(self):
        print("This is Child class")

obj = Child2()
obj.grandparent()
obj.parent()
obj.child()


# 4. Hierarchical Inheritance
print("\n4. Hierarchical Inheritance")

class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    def dog_sound(self):
        print("Dog barks")

class Cat(Animal):
    def cat_sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
d.dog_sound()

c.sound()
c.cat_sound()