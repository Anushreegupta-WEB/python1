

# def range(*args):
#     if len(args)==1:
#         a=(args)
# range(1,2,3)





                                            #RECURSION
# print numbers from 1 to 30 without using for and while loop and multiple print functions.
# def number(n):
#     print(n)
#     if n==30:
#         return
#     number(n+1)
# number(1)

#OR
# def number(n):
#     if n==31:
#         return
#     print(n)
#     number(n+1)
# number(1)


# IN RECURSION After defining a function we have to write stop condition or +1 likhna like range





                                        #BACKTRACKING
# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#         hello3()
#         print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()
       



"""def number(n):
    if n==31:
        return
    number(n+1)
    print(n)
number(1)
isme reverse hogya kyuki hum n print krna chah rhe pr tbtk n+1 call hogya toh print(n) stack
 memory me chla gya baad me print hoga isiliye reverse hoga."""



# # Create a function largest() that takes three numbers and returns the largest number.
# def largest(a,b,c):
#     print(a>b or b>c or c>a)
# largest(10,20,30)


#Create a function is_prime() that takes a number and returns "Prime" if the number is prime, otherwise returns "Not Prime".
def prime(a):
    count=0
    for i in range(2,a//2+1):
        if a%i==0:
            count+=1
    if count>=1:
        print(" not prime")
    else:
        print("prime")
          
prime(7)


#Create a function sum_of_digits() that takes a number and returns the sum of its digits.
def sum(a):
    sum=0
    while a!=0:
        sum=sum+(a%10)
        a=a//10
    print(sum)
sum(1234)


#Create a function reverse_number() that takes a number and returns its reverse.
def reverse(a):
    rev=0
    while a!=0:
        rev=rev*10 + a%10
        a=a//10
    print(rev)
reverse(1234)


#Create a function is_palindrome() that takes a number and checks whether it is a palindrome.
def palindrome(a):
    rev=0
    n = a
    while a!=0:
        rev=rev*10 + a%10
        a=a//10
    print(rev)
    if rev==n:
        print("palindrome")
    else:
        ("not palindrome")
palindrome(1221)



#Create a function gcd() that takes two numbers and returns their Greatest Common Divisor (GCD).
def gcd(a,b):
    pass


#Create a function largest_digit() that takes a number and returns the largest digit present in it.
def largest(a):
    largest = None
    while a!=0:
        z=a%10
        if largest is None and z>=largest:
            print(z)
        a=a//10
largest(6789)