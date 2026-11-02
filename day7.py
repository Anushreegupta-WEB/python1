#Q1) write a python program that accepts an  english alphabet from the user and check wheter it is 
# vowel or consonants

ch = input("enter the letter")
if ch in "aeiouAEIOU":
    print("the letter is vowel")
else :
    print("the letter is consonant") #..............
# but if we add capital letter so it will give consonant because that is not mentioned in condition so we use 'in' operator
# where we can add all letters of vowel together without writing or again n again.

#Q2) 
#a = int(input("enter marks of english"))
#b = int(input("enter marks of science"))
#c = int(input("enter marks of maths"))

#if a>=40 and b>=40 and c>=40:
    #print("pass")
#else:
    #print("fail")


# Q3)
a = int(input("enter 1st number :"))
b = int(input("enter the 2nd number :"))
c = int(input("enter the 3rd number :"))

if a==b==c:
     print(f"all are equal")
elif a==b or b==c or c==a :
    print(f"two numbers are equal")
else :
    print(f"all are different")


#Q4) 
age = int(input("enter the age"))

if age<5 :
    print(f"ticket is free")
elif 5<=age<=17 : #you can also use 'and' operator : age>=5 and age<= 17
    print(f"ticket is 100 rs")
elif 18<=age<=59 : # age>=18 and age<=59
    print(f"ticket is 200 rs")
else :
    print(f"ticket is 120 rs")

# alternate method;
if age < 5:
    print("ticket is free")
elif age < 18:
    print("ticket is of 100 rs")
elif age < 59 :
    print("ticket is of 200 rs")
else :
    print("ticket is of 120 rs")