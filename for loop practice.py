# 23/09/26


#1] Take an integer N as input and count how many numbers from 1 to N are divisible by 3.
# n = int(input("enter number: "))
# count = 0
# for i in range(1,n+1):
#     if i%3==0:
#       count=count+1
# print(count)



#2] Take N numbers as input and determine the largest number among them.
# n = int(input("enter no of terms: "))
# largest = None
# for i in range(1,n+1):
#     num=int(input("enter N: "))
#     if largest is None or num>largest:
#         largest=num
# print(f"largest no. is {num}")          



# 3] Take N numbers as input. Calculate their average.
# n = int(input("enter no. of terms: "))
# sum=0
# for i in range(1,n+1):
#     a = int(input("enter number: "))
#     sum=sum+a
#     average=(sum/n)
# print(average)



# 5] Take an integer N as input and print all the numbers from 1 to N that are divisible by 10.
# n = int(input("enter number: "))
# for i in range(1,n+1):
#     if i%10==0:
#         print(i)








# 4]Take an integer N as input and check whether it is a perfect number.
# A perfect number is a number whose proper factors add up to the number itself.

# n = int(input("enter number: "))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#     print("perfect number")
# else:
#     print("not a perfect number")





#Take an integer N as input and print all the numbers from 1 to N that are divisible by 10.
# n = int(input("enter number: "))
# for i in range(1,n+1):
#     if i%10==0:
#         print(i)















#24/09/26
# Q1. Difference between Sum of Odd numbers and Sum of Even Numbers
# Take an integer N as input. Calculate the sum of even numbers and the sum of odd numbers from 1 to N,
# then find the difference between the two sums.

# n = int(input("enter number: "))
# sume=0
# sumo=0
# for i in range(1,n+1):
#     if i%2==0:
#         sume+=i
#     else :
#         sumo+=i
# print(f"diiference btw two sum is {sume}-{sumo} = {sume-sumo}")    



# 2] Take N numbers as input and calculate the difference between the largest and smallest number.
# n = int(input("enter no of terms: "))
# largest=None
# smallest=None
# for i in range(1,n+1):
#     num=int(input("enter number: "))
#     if largest is None or num>largest:
#         largest=num
#     elif smallest is None or num<smallest:
#         smallest=num
# diff= largest - smallest
# print(f"difference btw largest and smallest is {diff}")



# 3] Take N numbers as input and determine the smallest number among them.
# n = int(input("enter no of terms: "))        
# smallest = None
# for i in range(1,n+1):
#     num=int(input("enter numbers: "))
#     if smallest is None or num<smallest:
#         smallest=num
# print(smallest)



# 4] Take N integers as input and count how many of them contain the digit 0.
n = input("enter no of terms: ")
# count=0
# for i in n:
#     if n in 0:
#         count+=1
# print(f"numbers containg digit 0 are {count}")   ..............




# 5] Take an integer N as input and count how many numbers from 1 to N end with the digit 5.
# n = int(input("enter N: "))
# count=0
# for i in range(1,n+1):
#     if i%5==0 and i%10!=0:
#         count+=1
# print(count)



# 6] Take an integer N as input and check whether its first digit and last digit are the same.


# ...................