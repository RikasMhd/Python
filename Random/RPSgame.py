import random
options=("Rock","Paper","Scissors")
player=""
computer=random.choice(options)

while player not in options:
    player=input("Enter Your Choice: ")

print(f"Player : {player}")
print(f"Computer : {computer}")

if player==computer:
    print("Match Tied!")
elif player=="Paper" and computer=="Rock":
    print("You Win!")
elif player=="Scissors" and computer=="Paper":
    print("You Win!")
elif player=="Rock" and computer=="Scissors":
    print("You Win!")

else:
    print("You Lose !")