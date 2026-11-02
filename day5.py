#we generally dont use boolean directly for variables we use it in comparison
#comparison operators  {compares only between only 2 values at a time}
# {== , > , <, >= , <= , != }

a = 10
b = 20

#print(a==b)
#print(12.5>12)

#print(12==12)
#print(13.4>78)
#print(23!=23)
#print(68>34)
#print(12>12)
#print(bool("")==False)
#print("H">45)  {string cannot be compared with numbers...it can compare only between different types of number
#  datatypes or two strings}


#logical operators {when you want to get a single result out of multiple comparisons
# that is if you want to compare between more than two values at a time we use logical operators}
# {and , or , not}

a = 10
b = 20
c = 30

print(c>a,c>b)
print(c>a and c>b)

# "and" operator says all the comparisons must be true then only answer will be true
#we use this operator when we want all values true
print(12==12 and 45!=478 and 60>33 and 45==56)
print(12==12 and 45!=478 and 60>33 and 56==56)

# "or" operator says out of all comparisons if atleast one comparison is true answer will be true
print(12==45 or 98>456 or 78.4!=78.4)
print(12==45 or 98<456 or 78.4!=78.4)

# "not" operator converts the answer to its opposite that is "true to false" and "false to true"
#print(not 12==12)

print((12==45 or 23==45 or not 12!=12) and (bool(34) and 34==34))


# there is the flow of program and to control that flow we use control flow statements.



