# 5/10/15     FUNCTIONS
#USED FOR REUSABILITY OF CODE 
# they are of 2 types:
# 1] built in
# 2] user defined ....which is defined by keyword "def"

#Parameters and Arguments:
#whenever we accept a value in function we use parameters(variables).
#whenever you want to provide values to these parameters you have to use arguments(input values are arguments).
# def addition(a,b):
#     print(a+b)
# addition(20,20)      #-> positional arguments
# addition(10,12)

#return: used to return value at place where we call. 

# def strongnumber(a):
    
#     sum=0
#     temp=a
#     while a!=0:     
#         z = a%10
#         fact = 1     #inside loop bcoz hume baar baar factorial ki value 1 chahiye.
#         for i in range(1,z+1):
#             fact=fact*i
#         sum = sum+fact
#         a//=10

#     if sum==temp:
#         print (temp)
 
# for i in range(1,100000):
#     strongnumber(i)


# #Types of parameters and arguments
# 1] Default parameters: parameters ko already value assign krdo and agr koi bhi value provide nhi kroge call krte time to 
# # default value se hoga pr default value agr h fr bhi hum function call krte time change kr skte h 
# .......we have to provide a value to our parameters
#        it cannot be creatwd before a normal parameter

# def addition(a,b=20,c=30):
#     print(a+b+c)
# addition(60)

#Default VS Positional arguments:
# def xyz(a,b,c):
#     print(a,b,c)
# xyz(12,c=60,b=50)






#1]  Create a function add() that takes two numbers as arguments and returns their sum.
# def addition(a,b):
#     print(a+b)
# addition(10,20)


#2] Create a function check_even_odd() that takes a number and returns whether it is Even or Odd.
# def check(a):
#     if a%2==0:
#         print("even number")
#     else:
#         print("odd number")
# check(105)


#3] Create a function square() that takes a number and returns its square.
# def square(a):
#     print(a**2)
# square(5)


#4] Create a function maximum() that takes two numbers and returns the greater number.
# def maximum(a,b=55):
#     if a>b:
#         print(f"{a} is greater than {b}")
#     elif b>a:
#         print(f"{b} is greater than {a}")
# maximum()


#5] Create a function check_number() that takes a number and checks whether it is Positive, Negative, or Zero.
# def check_number(a):
#     if a>0:
#         print("positive")
#     elif a<0:
#         print("negative")
#     else:
#         print("zero")
# check_number(-7)


#6] Create a function simple_interest() that takes P, R, and T and returns the Simple Interest.
# def simpleintrest(P,R,T):
#     SI=(P*R*T)/100
#     print(SI)
# simpleintrest(100000,4.8,2)


#7] Create a function cube() that takes a number and returns its cube.
# def cube(a):
#     print(a**3)
# cube(5)


#8] Create a function eligible() that takes age as an argument.
# If age is 18 or above, return "Eligible", otherwise return "Not Eligible".
# def eligible(a):
#     if a>=18:
#         print("eligible")
#     else:
#         print("not eligible")
# eligible(10)


#9] Create a function factorial() that takes a number and returns its factorial.
# def factorial(a):
#     fact=1
#     for i in range(1,a+1):
#         fact=fact*i
#     print(fact)
# factorial(5)


#10] Create a function count_digits() that takes a number and returns the total number of digits.
# def countdigits(a):
#     count=0
#     while a!=0:
#         z=a%10
#         count+=1
#         a=a//10
#     print(count)
# countdigits(1299345)