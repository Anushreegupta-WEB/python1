#Q1] perfect number or not...

# n = int(input("enter your number: "))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#     print("perfect number")
# else:
#     print("not a perfect number")

#Q2] Fibonacci series..
# n = int(input("enter number of terms: "))
# a=0
# b=1
# for i in range(1,n+1):
#     print(a)
#     c=a+b                #yha bhi print kr skte but not after a=b kyuki vha a ki value change ho jayegi to 0 se start nhi hoga
#     a=b
#     b=c




# Q3] Currency ques
# n = int(input("enter amount: "))

# count=0
# while n!=0:
#     if n>500:
#         n = n//500
#         count=count+1
#         rem=n%500
#         print(f"500 notes are {count}")
#     elif 200<=rem:
#         n = n//200
#         count+=1
#         rem=n%200
#         print(f"200 notes are {count}")
#     elif 100<=rem:
#         n = n//100
#         count=count+1
#         rem=n%100
#         print(f"100 notes are {count}")
#     elif rem>=50:
#         n = n//50
#         count+=1
#         rem=n%50
#         print(f"50 notes are {count}")
#     elif rem>=20:
#         a = n//20
#         count=count+1
#         rem=n%20
#         print(f"20 notes are {count}")
#     elif rem>=10:
#         n = n//10
#         count+=1
#         rem=n%10
#         print(f"10 notes are {count}")
#     elif rem>=5:
#         a = n//5
#         count=count+1
#         rem=n%5
#         print(f"5 notes are {count}")
#     elif rem>=2:
#         a = n//2
#         count+=1
#         rem=n%2
#         print(f"2 notes are {count}")
#         a = n//1
#         count=count+1
#         print(f"1 notes are {count}")
# print(f"min notes required for amount {n} is {count}")




#ATM Machine simulation:
# correct_pin=1234
# pin=int(input("enter pin: "))
# for i in range(3):
#     if pin==correct_pin:

    
