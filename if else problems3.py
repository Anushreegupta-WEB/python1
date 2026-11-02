# **Q1. Eligibility Assessment**

# A system needs to determine whether a candidate is eligible to participate in a particular examination. 
# The candidate is considered eligible only if their age is **18 or above**. Take the candidate’s age as 
# input and display whether the candidate is eligible or not.

age = int(input("enter candidate's age"))
if age>= 18:
    print("eligible for examination")
else:
    print("not eligible for examination")


# **Q2. Transaction Validation**

# An online payment system validates a transaction based on the available account balance. If the requested transaction 
# amount is **less than or equal to the available balance**,the transaction should be approved; otherwise, 
# it should be rejected. Take balance and transaction amount as input.

a = float(input("enter the amount"))
b = float(input("account balance is"))
if a<=b:
    print("transaction approved")
else:
    print("transaction rejected")


# **Q3. Temperature Monitoring**

# A monitoring system needs to classify the current temperature condition.
# If the temperature is **greater than 30°C**, display "High Temperature"; otherwise, display "Normal Temperature".

i = float(input("enter temperature"))
if i>30:
    print("high temperature")
else:
    print("normal temperature")


# **Q4. Academic Performance Check**

# An educational portal evaluates whether a student has successfully cleared an examination. A student is considered to 
# have passed if their marks are **50 or above**. Take the marks as input and display the appropriate result.

a = int(input("enter marks: "))
if a>=50:
    print("pass")
else:
    print("fail")


# **Q5. Access Control System**

# A digital system grants access to a user based on their entered password. If the entered password matches 
# the predefined password **12345**, access should be granted; otherwise, access should be denied.

a = int(input("enter password"))
if a==12345:
    print("access granted")
else:
    print("access denied")


# **Q6. Discount Verification**

# An e-commerce platform provides a discount only to customers whose purchase amount reaches a specified threshold. 
# If the purchase amount is **₹2000 or more**, the customer receives a discount; otherwise, no discount is provided.

t = int(input("enter purchasing amt: "))
if t >= 2000:
    print("discount provided")
else:
    print("no discount")


# **Q7. Number Classification**

# A mathematical processing system receives an integer and needs to determine its numerical category. If the number
# is **greater than zero**, classify it as "Positive"; otherwise, classify it as "Non-Positive".

u = int(input("enter number"))
if u > 0:
    print("positive number")
elif u==0:
    print("number is 0")
else:
    print("number is negative")


# **Q8. Attendance Requirement**

# An academic institution has established a minimum attendance requirement for students appearing in an examination. 
# A student is permitted to appear if their attendance
#    percentage is **75 or above**. Take attendance percentage as input and display the student’s eligibility status.

e = float(input("enter attendence percent: "))
if e >= 75:
    print("eligible")
else:
    print("not eligible")


# **Q9. Security Verification**

# A security application determines whether a user has entered a valid security code. 
# If the entered code is equal to **9999**, display "Access Granted"; otherwise, display "Access Denied".

o = int(input("enter code"))
if o==9999:
    print("access granted")
else:
    print("access denied")


# **Q10. Delivery Charge Assessment**

# An online shopping platform determines whether a customer qualifies for free delivery. If the total order 
# value is **₹1000 or more**, the customer receives free delivery; otherwise, a delivery charge is applicable.

h = float(input("enter shopping amount: "))
if h >= 1000:
    print("free delivery")
else:
    print("delivery charge is applicable")