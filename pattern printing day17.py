# Day 17[1/10/26] and 18[3/10/26]

#SQUARE PATTERN PRINT
# n = int(input("enter the rows and column for square"))
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print("")                 #end="" for same line kyuyki by default vo next line me chla jata 
                 # empty print likha h taki next line me aaye by default hota h 



#RECTANGLE PATTERN PRINT
# l = int(input("enter length of rect: "))
# b = int(input("enter breadth of rect: "))
# for i in range(b):
#     for j in range(l):
#         print("*",end="")
#     print("")  



# LOWER RIGHT ANGLE PRINT
# n = int(input("enter N"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()



# UPPER TRIANGULAR PATTERN PRINT
#1st way
# n = int(input("enter N"))
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

#2nd way
# n = int(input("enter N"))
# for i in range(1,n+1):
#     for j in range(1,n-i+1+1):
#         print("*",end="")
#     print()



#SQUARE WITH SPACE PATTERN PRINT
# n = int(input("enter side of square: "))
# for i in range(1,n+1):
#     for j in range(n):
#         print(" ",end="")              # 1st loop for space
#     for k in range(1,n+1):             # 2nd loop for star 
#         print("*",end="")
#     print("")



#PARALLELOGRAM PATTERN PRINTING
# n = int(input("enter N: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(" ",end="")
#     for k in range(1,n+1):
#         print("*",end="")
#     print("")              #consider it as a two different shapes 1st as lower triangle and 2nd as square and combine it.



#OPPOSITE OF ABOVE QUES
#1st way
# n = int(input("enter N: "))
# for i in range(n,0,-1):    
#     for j in range(1,i+1):
#         print(" ",end="")
#     for k in range(n):
#         print("*",end="")
#     print("")

# #2nd way
# n = int(input("enter N: "))
# for i in range(1,n+1):    
#     for j in range(1,n-i+1+1):
#         print(" ",end="")
#     for k in range(n):
#         print("*",end="")
#     print("")



#ARROW PATTERN PRINTING
# n = int(input("enter N: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(" ",end="")
#     for k in range(1,n+1):
#         print("*",end="")
#     print("")
# for i in range(1,n):
#     for j in range(1,n-i+1):
#         print(" ",end="")
#     for k in range(1,n+1):
#         print("*",end="")
#     print()
    


#DOUBLE TRIANGLE
# n = int(input("enter N: "))
# for i in range(1,n+1):
#     for j in range(1,n-i+1):
#         print(" ",end="")
#     for k in range(1,n+1):
#         print("*",end="")
#     print()



# #INVERTED DOUBLE TRIANGLE
# n = int(input("enter N: "))
# for i in range(1,n+1):
#     for j in range(1,i-1+1):
#         print(" ",end="")
#     for k in range(n-i):
#         print("*",end="")
#     print()



# # Output:
# # 1
# # 12
# # 123
# # 1234
# # 12345
# n = int(input("enter n: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(f"{j}",end="")
#     print()


# Output:
# 12345
# 1234
# 123
# 12
# 1
# n = int(input("enter n: "))
# for i in range(1,n+1):
#     for j in range(1,n-i+1+1):
#         print(f"{j}",end="")
#     print()


# Output:
# *
# **
n = int(input("enter n: "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()