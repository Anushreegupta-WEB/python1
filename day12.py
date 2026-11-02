# #print odd numbers from 1 to 20
# for i in range(1,21):
#     if i%2==0:
#         continue
#     print(i)
# #it prints odd numbers bcoz jese hi if condition will be true continue read hoga or uske karan print read hi nhi hoga 
# #or if condition jb true nhi hogi to vo direct print ko read krega.

# for i in range(1,31):
#     print(i)
# else:
#    print("all numbers printed")


# for i in range(1,31):
#     print(i)
#     if i==25:
#         break
# else:
#    print("all numbers printed")
# #break chlega to else nhi chlega and vice versa.

# n = int(input("enter number"))
# for i in range(2,(n//2)+1):
#     if n%i==0:
#         print("composite number")
#         break
# else:
#     print("prime number")
# factor me kbhi bhi n ke factor n/2 ki value ke upr nhi hoge that is range till n/2 rakho


# n = int(input("enter your range"))
# for j in range(2,n+1):
#     for i in range(2,(j//2)+1):
#         if j%i==0:
#             break
#     else:
#         print(j)



#take input of two numbers a and b and finds its hcf.
# humesha loop chhote number ka setup krna kyuki hcf huymesha chhote number me hota h  us chhote number se bda to hcf nhi hi ho skta..
a = int(input("enter 1st number: "))
b = int(input("enter 2nd number: "))
if a>b:
    for i in range(b,0,-1):
        if b%i==0 and a%i==0:
            print(f"HCF is {i}")
            break
elif b>a:
    for i in range(a,0,-1):
        if a%i==0 and b%i==0:
            print(f"HCF is {i}")
            break
else:
    print(f"HCF is {a}")
#humesha chhote number ki range lo taki loop kam baar run ho to time complexity reduces.
#range ulti start krte h bcoz highest common chahiye hot h hume or jese milta h jo common or hoghest ho to fr break krdenge.

