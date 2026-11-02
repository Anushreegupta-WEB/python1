#If - else statement: we use these when conditions are needed.

#age = int(input( "please tell your age :-"))

##if age >= 18:
    #print("you are eligible to vote!")
#else:
     #print("you are not eligible to vote!")

#PROGRAM
#money = int(input("tell the amount : -"))

#if money == 10:
     #print("I will have chocobar!")
#elif money == 20:
     #print("I will have soft drink!")
#elif money == 50:
     #print("I will have burger!")
#elif money == 100:
     #print("I will have a silk !")
#elif money == 200:
     #print("I will have a meal! ")
#else:
     #print ( "I will have two meals")

#last me you can end with elif or else ...if you end with else then if any other amount that is mentioned above is entered it will 
# come else one..but if you end with elif and write condition and enter the amt that is not mentioned so nothing will come.
#program will not run.


#accept two number and print greatest of them

a = int(input("tell your 1st number"))
b = int(input("tell your 2nd number"))
if a > b :
     print(f"{a} is greater than {b}")

elif b > a:
     print(f"{b} is greater than {a}")

else:
     print("both numbers are equal")

     # jb edge values ki problem ho write condition in elif and equal vala else me aajayega.

#accept an integer and check whether it is an even or odd number
a = int(input("enter the number : "))

if a % 2 == 0:
     print("number is even!")
else:
     print("number is odd!")