"""DAY26 and DAY27(17/10/26) and DAY28(21/10/26)"""



# :::::DICTIONARY:::::
"""
1. Denoted by {curly braces}
2. Dictionary is the combination of multiple Keys:Values
3. It is mutable in nature.     (value change kr skte h key nhi)
4. It is hetrogenous in nature.
5. It is ordered,         (jesi bani h vesi print hogi)
6. Values can be duplicate but key cannot be duplicate (unique).
"""

# #d = {}   #Empty dictionary
# d = {1:10,2:20,3:30}
# print(d[1])
# """ To access any value in dictionary we have to use its key """
# d[3] = 100
# print(d)

# d = {1:10,2:20,3:30,2:100}
# print(d)     #if written in this way it will substitute the value at key 2 it will overwrite.

# d = {1:10,2:20,3:30,4:40}
# d[5] = 50    #creating new key and assigning value.
# print(d)

# #agr hum direct loop run krte h dictionary me like """for i in d""" to we get key.
# d = {1:10,2:20,3:30,4:40}
# for i in d:
#     print(i,d[i])
"""to get both key and value"""


# #Methods in Dictionary
"""1.  .keys() - to give only keys of dictionary"""
d = {1:1.0,2:2.0,3:3.0,4:10.89}
# print(d.keys())

"""2.  .values - will give all the values of dictionary"""
# print(d.values())

"""3.  .items() - will give both keys and values from the dictionary"""
# print(d.items())

for key,value in d.items():
    print(key,value)

"""4. .pop(key) - remove the value and key from dictonary  """
print(d.pop(3))
print(d)

"""5.  .get - to add key and value in the dictonary """
# if key exists so uski value mil jayegi agr exist nhi kregi to by default none aayegi
# we can change the value of default uski value likh kr
print(d.get(6,"meeee"))
print(d.get(2,"you"))

"""6. .update()"""
"""MERGING OF DICTIONARY"""
#We use update:::
a = {"ravi":40,"mee":100}
b = {"sita":77,"you":99}
a.update(b)
print(a)
#jisko update krna h usko update me likho and jispr krna h usko print pr.

"""7. .len() - length of dictionary(total number of keys)"""
d = {1:10,2:20,3:30,4:40}
print(len(d))





#QUESTIONS
# @Q1] Print each key
a = {"ravi":80,"rohan":33,"chirag":22,"devraj":100}
#1st way
print(a.keys())

#2nd way
for i in a:
    print(i)

#3rd way
for key,value in a.items():
    print(key)


#Q2] print sum of all the marks.
#1st way
sum = 0
for i in a.values():
    sum = sum+i
print(sum)

#2nd way
sum = 0
for key,value in a.items():
    sum = sum + value
print(sum)


#Q3] print student who scored more than 80
for key,value in a.items():
    if value>=80:
        print(key)
    

#Q4] find and the the student with greatest marks using only for loop.
a = {"ravi":80,"rohan":33,"devraj":100,"chirag":22}
top = ""
highest = 0
for key,value in a.items():
    if value >= highest:
        highest = value
        top = key
print(top,highest)
#top so that name bhi store ho if we dont make this so last key ka name print hoga


#Q5] Create a dictionary of numbers and their squares of 1 to 5.
square = {}     #to create dictonary requires empty dictonary
for i in range(1,6):
    square[i] = i*i
print(square)


#Q6] add 5 bonus marks to everyone in dictonary.
a = {"ravi":80,"rohan":33,"chirag":22,"devraj":100}
for i in a:
    a[i] = a[i] + 5
print(a)







                    
"""TUPLE"""                
"""tuple is an ordered,immutable collection"""
#once you create it, you can't change,add or remove items.
#if it has indexing so it is ordered and vice versa.

"""1. Allocated by ()parenthesis """
t = () #empty tuple
print(type(t))

"""2. they are ordered means they have indexes"""

"""3. they are hetrogenous - mixed datatypes are allowed"""
t = (1,2,3,4,"hello",32.7,True,22,45)

"""4. duplicate items are allowed"""
t = (1,1,2,3,4,4)
print(t)

"""5. tuple is completely immutable - cannot assign values"""
t = (1,2,3,4)
#t[3] = 100    #(not possible)

"""6. slicing can be done"""
print(t[::-1])




#METHODS
t = (1,2,1,2,1)
#1. .count() - count the no. of occurence of any value
print(t.count(1))

#2. .index - show the index location of the first occuring element.
print(t.index(2))




#OPERATIONS
"""1. concatenation - two tuples can concatenate"""
"""two tuples cannot be subtracted"""

"""2. repetition"""
t1 = (1,2)
t2 = (3,4)
print(t1 + t2)
print(t1 * 5)


t = (1,2,[2,3,4])
t[2].append(100)
print(t)

