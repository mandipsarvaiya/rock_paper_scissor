"""
input : rock, paper,sccisor
computer choice(using random module)
Result print

case 
paper vs paper : tie
paper vs rock : paper win
paper vs scissor : scissor win

rock vs rock : tie
rock vs paper : paper win
rock vs scissor : rock win

scissor vs scissor : tie
scissor vs rock : rock win
scissor vs paper : scissor win

"""

import random

item_list = ["Rock","Paper","Scissor"]

user_choice = input("enter your choice :")
computer_choice = random.choice(item_list)

print("user choice : ",user_choice)
print("computer choice : ",computer_choice)

if user_choice == computer_choice:
    print("Match tie")

elif user_choice == "Rock":
    if computer_choice == "Paper":
        print("Computer win")
    else:
        print("User win")

elif user_choice == "Paper":
    if computer_choice == "Scissor":
        print("Computer win")
    else:
        print("User win")

elif user_choice == "Scissor":
    if computer_choice == "Rock":
        print("Computer win")
    else:
        print("User win")