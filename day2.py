name = "Harsh"
#everything inside a string has a unique code called unicode and to find that 
#we have to use ord() function.
print(ord("H"))
print(ord("r"))

#INDEXING
# every element inside string can be accessed using index.
# there are two types of indexing 
#1] positive indexing starting from 0
#2] negative indexing starting from -1
s = "ROBOT 922"

print(s[-5]),s[4]
#output = T

print(s[7])
#output = 2

#Slicing
#whenever you want to extract a portion of your string you can use slicing.
#there are 3 points in slicing [start:stop:steps]
#these steps take index value of string, enclosed in [] seperated by :

a = "ROBOT 922"
print(a[0:5:1])
print(a[6:9:1])
print(a[0:5:2])

print(a[4:8:3])


#Default values of slicing

print(a[::])
print(a[4:])
print(a[:3:2])

print(a[2::5])

#type conversion
#1) int() , float() , str() , bool()
