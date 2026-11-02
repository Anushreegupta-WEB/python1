#if we apply if condition inside another if it is known as "nested if"

#Q1)
num = int(input("enter the number :"))
if num>0:
    print("positive")
    if num>10:
        print("number is greater than 10")
    else:
        print("number is less than 10")
else:
    print("number is negative")
#we can do this by previous method of and operator but this is standard


#Q2) 
num = int(input("enter the number"))

if num%2==0 and num%4==0:
    print("number is even and div by 4")
elif num%2==0 and num%2!=0:
    print("number is even but not div by 4")
else:
    print("number is odd")


if num%2==0:
    print("even")
    if num%4==0:
        print("divisible by 4")
    else:
        print("not divisible by 4")
else:
    print("odd number")


#Q3)
pin = int(input("enter the pin"))

if pin == 1234:
    print("pin is correct")
    amt = int(input("enter the withdrawl amount"))
    if amt<=5000:
     print("withdrawl successful")
    else:
     print("withdrawl unsuccessful")
else:
    print("pin is incorrect")


#Q4)
a = int(input("enter 1st number"))
b = int(input("enter 2nd number"))

if a>=b:
    print(f"{a} is greater than {b}")
    if a%2==0:
        print("1st number is even")
    else:
        print("1st number is odd")
else:
    if b%2==0:
        print("2nd number is even")
    else:
        print("2nd number is odd")
     


#Q5)
a = int(input("enter the number"))
if a==0:
 print("number is zero")
elif a>0:
    print("a is positive")
    if a%2==0:
        print("even")
    else:
        print("odd")
elif a<0:
    print("a is negative")
    if a%2==0:
        print("even")
    else: 
        print("odd")


