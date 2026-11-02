#operators

#1] arithmetic operators
#(+, -, * ,/, //[flow divison], % [modulous] ,**[exponent])

a = 30 
b = 20
print(a + b)
print(a - b)
print(a * b)
print(20/5) #it will give float but if you want integer add int 
print(int(20/5))

# // is used to convert any float values into integer without writing word int  that is it will remove values after decimals
print(20//5)

#  when you are using ** means you are using power
print(5**3) # means 5 ki power 3

# when you want to get remainder of any divison we use modulous % or when we want to check divisiblity
print(62//5)
print(62%5)


#take inputs of principle, rate and time and find simple intrest
#P = int(input("principle :"))
#R = float(input("rate :"))
#T = int(input("how many years :"))
#SI = (P*R*T)/100
#print (f"your simple intrest is {SI}")

#P = int(input("give principal"))
#R = float(input("give rate"))
#T = int(input("number of years"))
#ci = (P*(1+(R/100))**T)-P 
#si = (P*R*T)/100

#print(f"your compund intrest is {ci} and your simple intrest is {si}")


# 2]assignment operators : it is used to assign the values also to reassign values

a = 12
a = a + 10
a = a + 10
print(a)

a = 10
a += 20
a -= 30
a += 10
a //= 2
a *= 2
print(a)

