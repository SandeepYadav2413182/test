import random
win=0
draw=0
loose=0
choice="yes"
while choice.lower()=="yes":
    print("\n                                      STATS\nWINS:",win,"                            LOSS:",loose,"                               DRAWS:",draw,"\n")
    user=input("Enter your choice (Rock/ Paper/ Scissor): ")
    user=user.lower()
    sys=random.randrange(1,3)
    if sys==1:
        if user=="rock":
            draw=draw+1
            print("system choice: Rock\nDRAW \nDo you want to continue to play (yes/no): ")
            choice=input("")
        elif user=="paper":
            win=win+1
            print("system choice: Rock\nWIN \nDo you want to continue to play (yes/no): ")
            choice=input("")
        else:
            loose=loose+1
            print("system choice: Rock\nLOOSE \nDo you want to continue to play (yes/no): ")
            choice=input("")
            
    if sys==2:
        if user=="rock":
            loose=loose+1
            print("system choice: Paper\nLOOSE \nDo you want to continue to play (yes/no): ")
            choice=input("")
        elif user=="paper":
            draw=draw+1
            print("system choice: Paper\nDRAW \nDo you want to continue to play (yes/no): ")
            choice=input("")
        else:
            win=win+1
            print("system choice: Paper\nWIN \nDo you want to continue to play (yes/no): ")
            choice=input("")
            
    if sys==3:
        
        if user=="rock":
            win=win+1
            print("system choice: Scissor\nWIN \nDo you want to continue to play (yes/no): ")
            choice=input("")
        elif user=="paper":
            loose=loose+1
            print("system choice: Scissor\nnLOOSE \nDo you want to continue to play (yes/no): ")
            choice=input("")
        else:
            draw=draw+1
            print("system choice: Scissor\nDRAW \nDo you want to continue to play (yes/no): ")
            choice=input("")
    if choice.lower()=="no":
        print("\n                                      STATS\nWINS:",win,"                            LOSS:",loose,"                               DRAWS:",draw,"\n")