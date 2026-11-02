#21/09/26


#### Q1. Print Squares
# Take an integer N as input from the user and print the square of each number from 1 to N.
# Example:
# Input: 5
# Output:1 4 9 16

# n = int(input("enter N: "))
# for i in range(1,a+1):
#     square=i**2
#     print(square)



#### Q2. Multiples of 5
# Take an integer N as input from the user and print all the numbers from 1 to N that are multiples of 5.

# Example:
# Input: 25
# Output:5 10 15 20 25

# n = int(input("enter number : "))
# for i in range(1,n+1):
#     if i%5==0:
#         print (i)




#### Q3. Count Even Numbers
#Take an integer N as input from the user and count how many even numbers are present from 1 to N.

# n = int(input("enter number : "))
# count = 0
# for i in range(1,n+1):
#     if i%2==0:
#      count= count+1
# print (f"total number of even numbers from 1 to {n} are {count}")     


# #### Q4. Sum of Even Numbers
# Take an integer N as input from the user and calculate the sum of all even numbers from 1 to N.
# Example:

# n = int(input("enter number : "))
# sum = 0
# for i in range(1,n+1):
#     if i%2==0:
#         sum = sum + i
# print(f"sum of all even numbers from 1 to {n} is {sum}")


## Q5. Reverse Counting with Even Numbers
# Take an integer N as input from the user and print all the even numbers from N to 1 in reverse order.
# Example:
# Input: 10
# Output:10 8 6 4 2

# a = int(input("enter number : "))
# for i in range(a,0,-1):
#     if i%2==0:
#         print(i)      # or remove if condition directly in range take steps -2


#### Q6.Count Positive Numbers
# Take N numbers as input and count how many of them are positive.
# Example:
# Input: 5
# Numbers: 4, -2, 7, -5, 9
# Output: 3


# n = int(input("enter no. of terms: "))
# count=0
# for i in range(n):
#     a=int(input("enter number: "))
#     if a>=0:
#       count=count+1
# print(count)




#### Q7. Count Vowels
# Take a string as input and count the total number of vowels (a, e, i, o, u) in it.
# Example:
# Input: education
# Output: 5
# n = input("write a string: ")
# count=0
# for ch in n:
#    if ch in "aeiouAEIOU":
#     count=count+1
# print(count)



#### Q8. Count a Specific Character
#Take a string and a character as input. Count how many times that character appears in the string.
# Example:
# String: banana
# Character: a
# Output: 3

# n = input("enter the string: ")
# a = input("enter the character: ")
# count=0
# for i in n:
#     if i in a:
#         count+=1
# print(count)













# 22/09/26

# **Q1. Weekly Attendance Analysis**
# An institution records the attendance status of a student for **7 consecutive days**. The status is entered as P for Present
#  and A for Absent.
# Write a program to determine the **total number of days the student was present and absent**.

# n = int(input("enter number of days: "))
# countP=0
# countA=0
# for i in range(1,n+1):
#    a = input("enter attendence status: ")
#    if a=="P":
#       countP+=1
#    elif a=="A":
#       countA+=1
# print(f"total no. of days for which student was present is {countP} and absent was {countA}")



#Q2] A factory inspects **10 products**. For each product, enter 1 if it passes inspection and 0 if it fails.
#Determine the **number of products that passed and failed** the inspection.

# n = int(input("enter number of products: "))
# countpassed = 0
# countfail = 0
# for i in range(1,n+1):
#    a = input("enter inspection status: ")
#    if a==1:
#       countpassed+=1
#    elif a==0:
#       countfail+=1
# print(f"no of products passed inspection are {countpassed}  and failed are {countfail}")  ............



# Q3]A person records the amount saved on **7 different days**.
# Write a program to calculate the **total savings** and determine how many days the savings were **greater than ₹500**.

# n = int(input("enter no. of days: "))
# sum=0
# count = 0
# for i in  range(1,n+1):
#    amt=int(input("enter amt saved: "))
#    if amt>=500:
#       count+=1
#    sum+=amt
# print(f"total saving is {sum} and no of days saving >= 500 is {count}")



# A household records its electricity consumption for **7 days**.
# Write a program to calculate the **total units consumed** and count how many days the consumption was **more than 10 units

# n = int(input("enter no. of days: "))
# sum=0
# count = 0
# for i in  range(1,n+1):
#    a=int(input("enter units consumed: "))
#    if a>=10:
#       count+=1
#    sum+=a
# print(f"total unit consumed is {sum} and no of days unit consumed >= 10units is {count}")



# A student has **10 classes**. For every class, enter P for Present and A for Absent.
# Calculate the student’s **attendance percentage** and display whether the student has **75% or more attendance**.
# n = int(input("enter no of classes: "))
# Pre=0
# for i in range(n):
#     s=input("enter attendence: ")
#     if s=="p":
#       Pre+=1
#     elif s=="a":
#        pre=0
# calc= (pre/n)*100
# if calc>=75:
#    print(f"more than 75% Attendence and att is {calc}")
# else:
#    print(f"less than 75 attendence and att is {calc}")
 #................................................
   





