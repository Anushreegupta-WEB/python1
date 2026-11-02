import random
# 1 - rock
# 2 - paper
# 3 - scissor
points_user=0
points_comp=0
while True:       
   
    print()
    print()      #just for adding space can remove it.
    if points_user==5:
        print("congratulations you won")
        break                    #ye conditions sirf tb run hogi jb conditions true hojaye
    elif points_comp==5:
        print("sorry computer won")
        break

    print(f"score of computer-{points_comp} , human-{points_user}") 

    comp=random.randint(1,3)                    #everything inside loop kyuki hume baar computer ka bhi input chahiye.

    print("1-rock,2-paper,3-scissor")              #bina print ke direct bhi input le skte.

    user = int(input("select your option: "))

    if user>=1 and user<= 3:                  #optional just isiliye if user 3 se bahar choose
                                            # kre toh agr user ne sirf 1,2,3 kiya to no need to write         
        if user==comp:
            print("its a draw")
        elif user==1 and comp==3:
            print("you won")
            points_user += 1
        elif user==2 and comp==1:
            print("you won")
            points_user += 1
        elif user==3 and comp==2:
            print("you won")
            points_user += 1
        else:
            print("computer won")
            points_comp += 1
    else:
        print("are u idiot choose btw 1 and 3")




        # create frontend using streamlet
num=input("enter : ")
print(len(num))