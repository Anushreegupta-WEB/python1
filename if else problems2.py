#### Q1. Exam Attendance
#Write a Python program to check exam eligibility:
#If attendance is 75% or above, print `"Eligible for Exam"`.

t = float(input("enter attendence percentage :"))
if t>75:
    print("eligible for exqam!")
else:
    print("not eligible for exam!")


#### Q2. Shopping Discount
# Write a Python program to check the discount :
#If shopping amount is ₹5000 or above, print `"20% Discount"`.
# Otherwise, print `"10% Discount"`.

a = int(input("entrer amount :"))
if a>=5000:
    print("20 percent discount")
else:
    print("10 percent discount")


# Q3) from notion file 16/09/26
age = int(input("enter age"))
if age<5:
    print("baby")
elif age>=5 and age<13:
    print("child")
elif age>=13 and age>18:
    print("teenager")
else:
    print("adult")


#Q4)
y = float(input("enter temperature :"))
if t <= 15:
    print("cold")
elif t <= 30:
    print("normal")
else:
    print("hot")


#Q5)
a = int(input("enter speed :"))
if a<30:
    print("very slow")
elif a<60:
    print("slow")
elif a<100:
    print("normal")
else:
    print("high speed")


#Q6)
i = int(input("enter salary :"))
if i<20000:
    print("low salary")
elif i<40000:
    print("average salary")
elif i<70000:
    print("good salary")
else:
    print("high salary")