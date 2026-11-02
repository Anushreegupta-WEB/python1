# #Q1. Print Numbers from 1 to N
# #Take an integer N as input from the user and print all the numbers from 1 to N using a for loop.

# a = int(input("enter integer N"))
# for i in range(1,a+1,1):
#     print(i)


# #Q2. Print Even Numbers
# #Take an integer N as input and print all the even numbers from 1 to N using a for loop.

# a = int(input("enter number N"))
# for i in range(2,a+1,2):
#     print(i)
                  # OR         
# a = int(input("enter N: "))
# for i in range(1,a+1):
#     if i%2==0:
#         print(i)



# #Q3. Print Odd Numbers
# #Take an integer N as input and print all the odd numbers from 1 to N using a for loop.

# a = int(input("enter N"))
# for i in range(1,a+1):
#    if i%2!=0 or i%2==1:
#     print(i)                            # or like 1st way of even function above ques


# #Q4. Find the Sum from 1 to N
# #Take an integer N as input and calculate the sum of all numbers from 1 to N using a for loop.

# a = int(input("enter N"))
# sum = 0
# for i in range(1,a+1):
#     sum=sum+i
# print(sum)              #print outside loop bcoz hume sirf final ans chahiye.


# #Q5. Multiplication Table
# #Take an integer N as input and print its multiplication table from 1 to 10 using a for loop.
# n = int(input("enter number"))
# for i in range(n,n*10+1,n):
#     print(i)
                                    # OR
# n = int(input("enter number: "))
# for i in range(1,n*10+1):
#     if i%n==0:
#         print(i)


# Q6. Print Each Character
# Take a string as input from the user and use a for loop to print each character on a separate line.
# Example :   let S=”python”
# a = input("enter the word: ")
# for i in range(len(a)):
#     print(a)             ............................


# Q7. Print the Table of -6
# Write a program to print the multiplication table of -6
# Example :  let n = -6
# n = int(input("enter the number: "))
# for i in range(n*10-1):
#     if i%n==0:
#         print(i)     ,,................


