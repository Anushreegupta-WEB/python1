# Day35[20/11/26] AND Day36[23/11/26]

"""POLYMORPHISM"""

# class Animal:
#     def __init__(self, name,age):
#         self.name = name
#         self.age = age

#     def details(self):
#         return f"your details are name is {self.name} and age is {self.age}"

# class Human(Animal):
#     def __init__(self,name,age,number):
#         super().__init__(name,age)
#         self.number = number

#     def details(self):
#         print(super().details())
#         print(self.number)

# obj = Human("Harsh",24,64458312385)

# obj.details()

#method overriding happens when you are applying inheritance and in both parent and child class you have same method name 
#so child class method overrrides the parent class method and the object of child class cannot access the parent class method .




"""ENCAPSULATION"""

# class Student:
#     def __init__(self):
#         print("abcd")
#     def show(self):
#         ("yuioiy")
#     def __init__(self):
#         print("e3rtyyu")

# obj = Student()
# obj.show


# class Student:
#     def __init__(self):
#         self.a = "Hello"            #public attribute
#         self._b = 22                #protected attribute
#         self.__name = "anushree"            #private attribute

#     def show_attribute(self):
#         print(self.__name)       #getter method: jo method private function ko call krta ya print krta.

# # agr change krna h jo private me likha h toh again class create kro
#     def change_name(self,name):
#         self.__name = name       #setter method: jo private function ki value set or change krdeta


#     def __secret(self):
#         print("this is private method")

#     def show_method(self):
#         self.__secret()
# obj = Student() 
# print(obj.a)
# print(obj._b)
# # print(obj.__c)       #cannot be accessed because private h
# obj.change_name("thankyou")
# obj.show_attribute()
# obj.show_method()




"""ABSTRACTION"""


# from abc import ABC, abstractmethod
# class Template(ABC):      #Abstarct base class/template class

#     @abstractmethod
#     def show(self):
#         pass

#     def display(self):
#         print("this is template class")

# class base(Template):
#     def show (show):
#         print("this is base class")

# obj = base()
# obj.show()
# obj.display()



# from abc import ABC,abstractmethod
# class Payment(ABC):

#     @abstractmethod
#     def pay(self,amount):
#         pass

#     def show(self):
#         print("this is payment class")

# class UPI(Payment):
#     def pay(self,amount):
#         self.amount = amount
#         print(f"Amount done {self.amount}")

# class Card(Payment):
#     def pay(self,amount):
#         self.amount = amount
#         print(f"payed by card {self.amount}")

# obj = UPI()
# obj2 = Card()

# obj2.pay(10000)
# obj2.show()
# obj.pay(2000)
# obj.show()

