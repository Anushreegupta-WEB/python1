#type conversion: 1] int  2] float  3]str  4]bool
# when you want to convert  from one datatype to another type use type conversion
#int,float,str are basic but if talk about bool there are some falsy values which will give false result if we convert to bool.
#these values are 0, "", 0.0, {}, [], False, none

a = 234
b = 67.78
c = 0
d = ""
e = True

print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print(bool(e))

#to convert float to integer: only value before decimal is printed
r = 56.76
print(int(r))

#input and output
#for providing output we have only one thing and that is print()

#how you can use variables while printing

name = "yash"
age = 20

#first way
print("hello how are you",name,"and your age is",age)
#second way  more simple
print(f"hello how are you {name} and your age is {age}")

#inputs are simple but make sure to have the right data type while taking inputs

name = input("what is your name :")
age = int(input("what is your age :"))
temp = float(input("what is the temperature :"))

#operators