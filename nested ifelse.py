# Question 1 — E-Commerce Return System 📦
# Input:# - Product category  : (electronics/clothing/food)  # - Days since purchase :  # - Product opened  : (yes/no)
# Conditions :# - Electronics: - ≤ 7 days:
#         - Opened no → Return Accepted
#         - Opened yes → Return Depends on Condition
#     - 7 days → Return Period Expired
# - Clothing - ≤ 15 days:
#         - Opened no → Return Accepted
#         - Opened yes → Return Accepted with Conditions
#     - 15 days → Return Period Expired
# - Food → Food Items Cannot Be Returned

a = input("enter product category : ")
b = int(input("enter days since purchase: "))
c = input("whether product is opened or not : ")

if a=="electronics":
    if b<=7:
        if c=="no":
            print("return accepted")
        else:
            print("return accepted with conditions")
    else:
        print("return period expired")
elif a=="clothing":
    if b<=15:
        if c=="no":
            print("return accepted")
        else:
            print("return accepted with conditions")
    else:
        print("return period expired")
elif a=="food":
    print("food items cannot be returned")


# Question 2 — Driving License Eligibility 🚗
# Input: - Age :
# - Learner license  : (yes/no)
# - Driving test passed : (yes/no)
# Conditions :- Age ≥ 18:
#     - Learner license yes:
#         - Test passed yes → License Approved
#         - Test passed no → Retake Driving Test
#     - Learner license no → Get Learner License First
# - Age < 18 → Not Eligible

a = int(input("enter age: "))
b = input("do you have learner license?: ")
c = input("driving test passed?: ")

if a>=18:
    if b=="yes":
        if c=="yes":
            print("license approved")
        else:
            print("Retake Driving Test")
    else:
        print("Get Learner License First")
else:
    print("not eligible")


#Question 3 — Internet Plan Selection 

# Input: - Plan type :(basic/premium)
# - Data usage :
# - Auto-renewal : (yes/no)
# Conditions : - Basic:
#     - Usage ≤ 100 GB → ₹499
#     - Usage > 100 GB:
#         - Auto-renewal yes → ₹599
#         - No → Upgrade to Premium
# - Premium:
#     - Usage ≤ 300 GB:
#         - Auto-renewal yes → ₹799
#         - No → ₹849
#     - Usage > 300 GB → Premium Limit Exceeded

x = input("enter plan type: ")
y = int(input("enter data usage: "))
z = input("do you want auto-renewal: ")

if x=="basic":
    if y<=100:
        print("rs 499")
    else:
        if z=="yes":
            print("rs 599")
        else:
            print("upgrade to premium")
elif x=="premium":
    if y<=300:
        if z=="yes":
            print(" rs 799")
        else:
            print("rs 849")
    else:
        print("premium limit exceeded")

# Question 4 — Restaurant Table Booking 🍽️
# Input: - Number of guests :
# - Table type : (normal/private)
# - Special occasion : (yes/no)
# Conditions : - Normal table:
#     - Guests ≤ 6 → Booking Available
#     - Guests > 6 → Choose Private Table
# - Private table:
#     - Guests ≤ 10:
#         - Special occasion yes → Private Table + Decoration
#         - No → Private Table Booked
#     - Guests > 10 → Maximum 10 Guests

a = int(input("enter number of guests: "))
b = input("table types: ")

if b=="normal":
    if a<=6:
        print("booking available")
    else:
        print("choose private table")
elif b=="private":
    c = input("is it special occasion: ")
    if a<=10:
        if c=="yes":
            print("private table + decoration")
        else:
            print("private table booked")
    else:
        print("maximum 10 guests")


# Question 5 — Check Scholarship Eligibility 
# Input: - Percentage :
# - Family income :
# - Sports achievement  : (yes/no)
# Conditions : - Percentage ≥ 80:
#     - Income ≤ ₹3 lakh → Full Scholarship
#     - Income > ₹3 lakh:
#         - Sports achievement yes → Partial Scholarship
#         - No → No Scholarship
# - Percentage 60–79:
#     - Sports achievement yes → Sports Scholarship
#     - No → Not 
# - Percentage < 60 → Not Eligible

a = int(input("enter percentage:"))
b = int(input("enter family income: "))
c = input("do you have sports achivement?: ")

if a>=80:
    if b<=300000:
        print("full scholarship")
    else:
        if c=="yes":
            print("partial scholarship")
        else:
            print("no scholarship")
elif 60<a<80:
    if c=="yes":
        print("sports scholarship")
    else:
        print("not eligible")

else:
    print("not eligible")