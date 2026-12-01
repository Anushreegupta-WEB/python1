# day31[16/11/26] AND day32[17/11/26] AND day33[18/11/26] AND day34[19/11/26]

# """OOPS"""
# #CLASSES AND OBJECTS

# class College:
#     pass
                                                                                                                                           
# #Attributes and methods (variables and function)
# # a variable defined inside a class is attributes.
# # a function defined inside a class is methods.

# class Animal:
#     name = "Lion"    #attribute
#     print()
#     def speak():    #method
#         print("lion roars")

# #everything inside a class is initialize only single time that means every line inside the class is going to get executed once.

# """accessing attributes and methods"""
# class Student:
#     name = "Anushree"
#     def details():
#         print("hello her name is anushree")

# # #access attributes::---
# # to access attribute we have to first access class   mtlb class ka name likho

# print(Student.name)

# #access method:::---
# Student.details()



# """Objects"""
# # if we call a class inside a variable that variable becomes an object
# class Animal:
#     name = "Lion"
# obj = Animal()
# print(obj.name)



# class Factory:
#     name = "Puma" #attribute
#     def details(self):
#         print(self)  #method
#         print("hello this is puma factory")

# a = Factory()
# ##objects can also access attributes and methods defined inside the class.
# print(a.name)
# a.details()
# #when you call any method using object your object location is stored in argument.


"""CONSTRUCTOR"""

# a constructor function is a type of dunder method that will be automatically called once an object is created and
# it will also capture the location of object in self.
# class Registration:
#     def __init__(self,name,age,no,gender):
#         self.name = name
#         self.age = age
#         self.number = no
#         self.gender = gender
#         print("hello")

# std1 = Registration("anu",20,12345678798,"female")
# std2 = Registration("ansh",22,23567743,"male")
# print(std1.name)
# print(std2.name)



# """TYPES OF ATTRIBUTES AND METHODS """
# # there are two types of attributes:
# # 1] class attributes
# # 2] objects/instance attribute

# class Factory:
#     location = "bhopal"     #class attribute

#     def __init__(self,ingredients):
#         self.ingredients = ingredients  #instance/object attribute

#     def details(self):       #instance/object method
#         print(self.ingredients)


#      #decorator : ab self object ki nhi class ki location capture krega
#     @classmethod
#     def factory_info(cls):          #class method
#         print("""hello your factory is located in {cls.location}""")

#     @staticmethod
#     def hello():
#         print("Hello I am a static method")

# obj = Factory("sugar")
# obj.factory_info()


# there are three types of methods:
# 1] instance/object method : when your method is targeting object location that method is known as instance methods
# jis method me self ho
# 2] class method : when your method is targeting class location that method is known as class method
# 3] static method : when you are not targeting any location you have to use static method


"""INHERITANCE"""

#inheritance works between classes.
#there will be a parent class and a child class and the child class will inherit all the properties (attributes and methods) 
#of parent class

class Factory:
    def __init__(self,milk,sugar):
        self.milk = milk
        self.sugar = sugar

    def quantity(self):
        print(f"total quantity will be {(self.milk + self.sugar)/1.5}")

class Factory_two(Factory):
    def __init__(self,milk,sugar,flavour):
        super().__init__(milk,sugar)
        self.flavour = flavour

    def flavou(self):
        super().quantity()
        print(f"your flavour is {self.flavour}")

a = Factory(10,4)
b = Factory_two(20,7,"chocolate")
a.quantity()
b.quantity()
b.flavou()


"""multilevel inheritance"""
# # class Animal:
# #     def __init__(self,species):
# #         self.species = species

# #     def details(self):
# #         print(f"you are a aninmal and your species is {self.species}")

# # class Human(Animal):
# #     pass

# # class Robots(Human):
# #     pass

# # obj = Robots()



''''MULTIPLE INHERITANCE'''
# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def hello(self):
#         print("hello")

# class Human:
#     def __init__(self,age):
#         self.age = age

#     def hello(self):
#         print("hello how are you")


# class Robot(Animal,Human):
#     def __init__(self,name,age):
#         super().__init__(name)         # or Animal().__init__(self,name)
#         Human.__init__(self,age)

# obj = Robot("anu",20)
# obj.hello()

# print(obj.name)
# print(obj.age)
        


    
"""HIERARICHAL INHERITANCE"""

# class Animal:
#     pass

# class Human(Animal):
#     pass

# class Robot(Animal):
#     pass







    