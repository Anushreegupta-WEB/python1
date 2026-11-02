# # Day 13 and 14 [28/09/26] 

# # #WHILE LOOP
# # somewhere same as if-else

# #QUES seperate the digits 5379

# a=int(input("enter your number: "))
# while a!=0:
#     print(a%10)
#     a = a//10  
# print(a)



# ##### DAY 14 :----


# # #Q1 find the sum of all the digits eg-123=6
# n = int(input("enter number: "))
# sum=0
# while n!=0:
#     sum=sum+(n%10)
#     n=n//10
# print(f"sum of digits is {sum}")      #greater than zero isiliye nhi lgaya kyuki agr n negative hogya to loop stop ho jayega



# #Q2] print the reverse of number eg:123
# #output:321

# n = int(input("enter number: "))
# rev = 0
# while n!=0:
#     rev= (rev*10) + (n%10)
#     n=n//10
# print(rev)



# #Q3] Palindrome number : reverse krne pr number same h to its a palindrome number.

# n = int(input("enter number: "))
# temp=n                       #temp isiliye bcoz n baar change horha h loop me toh kese compare krte.
# rev = 0

# while n !=0:
#     rev = (rev*10)+(n%10)
#     n = n//10
# if rev==temp:
#         print("palindrome number")
# else:
#         print("not a palindrome")



#seperate the digits.


# n = int(input("enter number: "))
# rev=0
# temp=n
# while n!=0:
#      rev=rev*10 + n%10
#      n//=10
# if rev==temp:
#      print("yes")
# else:
#      print("not")


# # 1] sum of digits
# n = int (input("enter number: "))
# sum = 0
# while n!=0:
#      sum = sum + n%10
#      n = n//10
# print(sum)


# # 2] reverse of digits
# n = int(input("enter number: "))
# rev = 0
# while n!=0:
#      rev=rev*10 + n%10
#      n = n//10
# print(rev)

     
                                   #    WORKSHEET

# Q1] 
# n = int(input("enter number: "))
# rev = 0
# while n!=0:
#     rev= (rev*10) + (n%10)
#     n=n//10
# print(rev)


#Q2]
# n = int(input("enter number: "))
# a=n
# rev = 0
# while n!=0:
#     rev=rev*10 + n%10
#     n=n//10
# if rev==a:
#     print("palindrome number")
# else:
#     print("not a palindrome number")


#Q3] 
# n = int(input("enter number: "))
# count=0
# while n!=0:
#     a=n%10
#     n=n//10
#     if a>=5:
#           count=count+1
# print(count)


# Q4]
# n = int(input("enter number: "))
# product=1
# while n!=0:
#     product = product*(n%10)
#     n=n//10
# print(product)


# Q5]
# n = int(input("enter number: "))
# while n!=0:
#     a=n%10
#     if a==7:
#         print("present")
#         break
#     elif a!=7:
#         n=n//10
    
  
    
        


# Q6]
# n = int(input("enter your number: "))   
# count=0
# while n!=0:
#     a=n%10
#     if a%3==0:
#           count=count+1
#     n = n//10
# print(count)



# Q7]
# n = int(input("enter your number: ")) 
# replace=0 
# while n!=0:
#     a=n%10
#     replace=replace*10 + 9
#     n=n//10
# print(replace)
    


# # Q8]
# n = int(input("enter your number: ")) 
# largest=0  
# while n!=0:
#     a = n%10
#     largest==n%10
#     if a > largest:
#         n=n//10
# print(a)


# Q9]
# n = int(input("enter your number: "))  
# while n!=0:
#      a=n%10 
#      if a%2==0:
#           n//=10
#           print("yes")
#           break
#      else:
#           print("no")
        #   break














# Take an integer N as input and check whether the sum of the factorials of its digits is equal to the original number.
# Example:145  o/p strong number

n = int(input("enter N: "))
while n!=0:
    fact = 1
    