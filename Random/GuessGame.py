"""
import random
min_int=1
max_int=10
ran=random.randint(min_int,max_int)
guesses=0

while True:
    guess=int(input("Enter Your Guess Number: "))
    guesses+=1
    
    if guess==ran:
        print(f"Correct ! The answer was {ran}")
        print(f"Number of guesses {guesses}")
        break

    elif guess>ran:
        print("Too high !Try again!")

    elif guess<ran:
        print("Too Low !.Try again!")

    elif min_int>guess or max_int<guess:
        print("Out of Range .Enter Number Between {min_int} and {max_int}")
    else:
        False

"""

import random
guesses=0
min_num=1
max_num=10
answer=random.randint(min_num,max_num)
is_runnning=True

print("Python Number Guessing Game")
print("Enter Number 1-10 ")
while is_runnning:
    guess=input("Enter Your Guess Number :")

    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        
        if guess<min_num or guess>max_num:
            print("This Number is Out Of Range")
            print(f"Please enter Number Between {min_num} and {max_num}")
        elif guess<answer:
            print("Too Low !.Try again!")
        elif guess>answer:
            print("Too high !.Try again!")
        else:
            print(f"Correct ! The answer was {answer}")
            print(f"Number of Guesses: {guesses}")
            is_runnning=False
                     
    else:
        print("Invalid Guess")
        print(f"Please select number between {min_num} and {max_num}")