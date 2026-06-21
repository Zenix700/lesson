# class Animal:
#     def say (self):
#         print("meow")

# class Cat(Animal):
#     pass

# cat = Cat()
# cat.say()

# class Ants:
#     def eat(self):
#         print("eda eda eda")

# class Bogomol(Animal, Ants):
#     pass

# bogomoll = Bogomol()
# pass

# bogomoll.say()
# bogomoll.eat()


# class A:
#     def hello(self):
#         print("A")

# class B:
#     def hello(self):
#         print("B")

# class C(A,B):
#     pass

# obj = C()
# obj.hello()


# class CanFly:
#     def fly (self):
#         print("ol")

# class CanSwim:
#     def swim(self):
#         print("ol")

# class Hero(CanFly, CanSwim):
#     pass

# obj = Hero()
# obj.ol()

# class Student:
#     count = 0 

#     def __init__(self, name):
#         self.name = name 
#         Student.count += 1

#     @classmethod
#     def total