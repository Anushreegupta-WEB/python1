# Q1. Positive or Negative
#Write a Python program to check whether a number is positive or negative.
#Input: `Enter number: 8`
#Output: `Positive`

a = int(input("enter the number"))
if a>0:
    print("number is positive")
else:
    print("number is negative")



## Q2. Even or Odd
#Write a program to check whether a number is even or odd.
#Input: `Enter number: 15`
#Output: `Odd`

a = int(input("enter the number"))
if a % 2 == int:
    print("number is even")
else:
    print("number is odd")


## Q3. Voting Eligibility
#Write a program to check whether a person is eligible to vote. Age should be 18 or above.
#Input:`Enter age: 20`
#Output:`Eligible to vote`

age = int(input("enter the age"))
if age>=18:
    print("eligible to vote!")
else:
    print("not eligible to vote!")


### Q4. Greater Number
#Write a program to check which of two numbers is greater.
#Output:`25 is greater`

a = int(input("enter 1st number :"))
b = int(input("enter 2nd number :"))
if a>b:
    print(f"{a} is greater than {b}")
elif b>a:
    print(f"{b} is greater than {a}")
else:
    print(f"both numberts are equal")


## Q5. Pass or Fail
#Write a program to check whether a student has passed or failed. Passing marks are 40.
#Input: `Enter marks: 56`
#Output: `Pass`

t = float(input("enter the marks :"))
if t>=40:
    print("pass")
else:
    print("fail")



## Q6. Check Zero
#Write a program to check whether a number is zero or not.
#Input: `Enter number: 0`
#Output: `Number is zero`   

r = int(input("enter the number :"))
if r==0:
    print("number is zero")
else:
    print("number is not zero")


## Q7. Divisible by 5
#Write a program to check whether a number is divisible by 5.
#Input: `Enter number: 25`
#Output: `Divisible by 5`

x = int(input("enter the number :"))
if x % 5 == 0:
    print("number is divisible by 5")
else:
    print("number is not divisible by 5") 


## Q8. Maximum of Two Numbers
#Write a program to print the maximum of two numbers.
#Input:78,45
#Output: `Maximum = 

u = int(input("enter the 1st number"))
v = int(input("enter the 2nd number"))
if u>v:
    print(f"maximum number is {u}")
else:
    print(f"maximum number is {v}")


## Q9. Temperature Check
#Write a program to check whether the temperature is hot or not. Consider temperature above 30°C as hot.
#Input:`Enter temperature: 35`
#Output:`It is hot`

a = float(input("enter temperature :"))
if a > 30:
    print("it is hot")
else:
    print("it is cold")

## Q10. Password Check
#Write a program that checks whether the entered password is correct. Assume the correct password is `"python123"`.
#Input:`Enter password: python123`
#Output: `Correct Password`

s = input("enter password :")
if s == "python123":
    print("correct password")
else:
    print("incorrect password") 

