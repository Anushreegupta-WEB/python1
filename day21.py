'''DAY21(7/10/25) AND DAY22(9/10/26) AND DAY23(12/10/26)  AND DAY24(13/10/26) AND DAY25(14/10/26) '''



# when you want to store multiple items we have to use data structure.

# 1.()  used in tuples
# 2.[]  used in list
# 3.{}  used in set and dictionary

#list
#1) hetrogenous nature - you can store multiple datatypes in one list by using commas
a = ["harsh",28,True,12.2,print()]


#2) indexing - same as string   


#3) mutable nature - you can change any value of your list
# l = [10,20,30,40,50]
# l[0]=10000
# print(l)

#loops on lists
l = [10,20,31,41,50]

#loop on values : i will access values
# values me kuch bhi ho skta h string bhi
# for i in l:
#     if i%2==0:
#         print(i)
                                                                                                                                                                                                                                                  
# loops on indexing : index is the location of your element
# indexing me humesha integer hi hota h 
# for i in range(len(l)):      # hume isme prob nhi h kyuki len humesha +1 chlta h jo hume range me likhna hi hota h
#     print(f"{i} -> {l[i]}")  
'''Is loop me values or index dono access kr skte'''

# List methods
# l=[45,12,89,98,55,44]
# l.sort()
# print(l)


# l=[10,20,30]
# l.append(40)     #to add element in list
# print(l)


#argument tb denge jb jese append me kuch add kiya

# l=[10,20,30,40]
# l.clear()
# print(l)


#whenever you dont want to change anything in refernce list we use (.copy)
# a=[10,20,30,40]
# b=a
# b[0]=100
# b.copy()
# print(a)


# a=[1,1,1,4,5,1,6]
# print(a.count(1))
"""a.extend()"""
# append sirf 1 variable ko add krskta h aage but excend range,value ko add kr skta h 


# a=[10,20,30,40]
# print(a.index(30))


#insert is used to add element anywhere in list at any index 
# a=[10,20,30,40]
# z=a.insert(3,50)
# print(z)
# print(a)


#pop to delete particular element
# a=[10,20,30,40]
# popped = a.pop(2)
# print(popped)
# print(a)


# print((a.sort(reverse=True)))



#Q1] print list in reverse order without using list methods
# """1st way"""
# a = [10,20,30,40,50]
# b=[]
# for i in range(len(a)-1,-1,-1):  #length bcoz we may not know the no. of elements in list
#     z = b.append(a[i])
# print(b)                  # a[i] likha bcoz hume index ke sath value bhi chahiye i se sirf index

# """2nd way"""    """by swaping indexes"""
# temp = len(a)-1
# for i in range(0,len(a)-1//2):
#     a[i],a[temp] = a[temp],a[i]        #syntax for swaping               or develop relation if dont want to write temp
#     temp=temp-1                                                        
# print(a)


# """3rd way"""
# n=len(a)
# for i in range(0,n//2):
#     a[i],a[n-i-1] = a[n-i-1],a[i]        #syntax for swaping                                                                    
# print(a)



#Q2] print positive and negative elements of list seperately.
# a=[10,-5,20,-3,0,8]
# print("positive")
# for element in a:         element lete taki alg se likhna pde ki konsa element h agr i liya to likhna pdega element=a[i]
#     if element>0:
#         print(f"{element}", end="")
# print("negative")
# for element in a:
#     if element<0:
#         print(f"{element}", end="")



#Q3] calculate average of all elements in a list.
# a = [10,20,30,40]
# sum=0
# for element in a:
#     sum += element
# print(f"average = {sum/len(a)}")



#Q4] find greatest element and its index.
# a = [2,96,69,77,145,20]
# max = a[0]
# index=0
# for i in range(len(a)):
#     element = a[i]
#     if element>=max:
#         max = element
#         index = i
# print(f"max is {max} at index {index}")


# Q5] Find the missing number in the list having numbers 1 to N.
# a = [1,2,4,5]
# n = len(a)
# og_n = n+1  
"""if dont want to do this use formula og_sum =((og_n)*(og_n+1))//2"""
# og_sum = 0
# for i in range(1,og_n + 1):
#     og_sum+=i
# realsum=0
# for element in a:
#     realsum+=element
# missing = og_sum-realsum
# print(missing)



#Q6] check whether list is sorted or not in ascending order.
# a = [10,20,30,40,50]
# for i in range(len(a)-1):    # n-1 li h range kyuki last me otherwise 2 no nhi milenge to compare
#     if a[i]>a[i+1]:
#         print("list is not sorted")
#         break
# else:
#         print("list is sorted")

# """2nd way"""
# is_sorted = True
# for i in range(len(a)-1):    
#     if a[i]>a[i+1]:
#          is_sorted=False
#          break
# if is_sorted:
#      print("list is sorted")
# else:
#      print("list is not sorted")
        


#Q7] Check whether the list isn palindromic or not.
# n = len(a)
# a = [2,3,15,15,3,2]
# is_palindromic=True
# for i in range(n//2):
#     if a[i] != a[n-i-1]:
#         is_palindromic = False
#         break
# if is_palindromic:
#     print("list is palindromic")
# else:
#     print("list is not palindromic")  .................



"""BUBBLE SORT"""
a = [64,34,25,12,22,11,9]
n=len(a)
iterations = 0
for i in range(n):
    for j in range(n-1-i):
        iterations += 1
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a,iterations)
