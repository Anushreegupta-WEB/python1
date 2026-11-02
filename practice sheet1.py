#Q 1: Write a Python program to print the first character of the given string.
a = "Python"
print(a[0])

#Q 2: Write a Python program to print the last three characters of the given string. 
b = "Computer" 
print(b[5:8:1])
print(b[-3::1])
#Q 3: Write a Python program to reverse the given string using slicing. 
c = "Python" 
print(c[-1:-7:-1]) 

#Q 4: Write a Python program to print every second character of the string. 
d = "abcdef" 
print(d[0:6:2])

#Q 5: The numbers are given as strings. Convert them into integers and print their sum. 
a = "25"
b = "15" 
print(int(a))
print(int(b))
x = int(a)
y = int(b)
sum = int(a) + int(b)
print(f"the sum of two numbers is {sum}")

#Q 6: The numbers are given as strings. Convert them into integers and find the remainder.
a = "27"
b = "5" 
print(int(a))
print(int(b))
remainder = int(a) % int(b)
print(f"the remainder is {remainder}")

#Q 7: Take a number as an input and print the cube of  it.
#input:t = 4 
t = int(input("enter the number :-"))
print(t**3)

#Q 8: Take three numbers as input and print their total and average.
#Input: 10, 20, 30 
r = int(input("enter 1st number"))
s = int(input("enter 2nd number"))
t = int(input("enter 3rd number"))
total = (r + s + t)
average = ((r+s+t)/3)
print(f"the toatl is {total}")
print(f"the average is {average}")

#Q 9: Take the price and discount percentage as input. Calculate the discount amount and final price. 
# Input: 2000, 10 
e = int(input("enter the price :"))
f = float(input("enter the discount percent:"))
u = e * (f/100)
v = e - u
print(f"the discounted amount is {u}")
print(f"the final price is {v}")

#Q 10: Take the temperature in Celsius as input and convert it into Fahrenheit. 
# Input: 25
#  Output: Fahrenheit = 77.0 
# Hint : (Formula: F = (C × 9/5) + 32 ) 
C = float(input("enter the temperature :"))
F = (C * (9/5) + 32)
print(f"the temperature in F is {F}")