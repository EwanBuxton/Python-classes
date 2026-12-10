
import random

#Generate a random integer between 1 and 100
number = random.randint(1,100)

#Introduction for the user
print("Welcome to the number guessing game")
print("I have thought of a number between 1 and 100")
print("You have 5 attemps to guess my number")
print("Good luck!")

#Gives the user 5 attempts
attempts = 5
for i in range (attempts):
    guess= int(input("Choose a number: "))
    
#Tells the user that if they guess the number then they win and the game finishes
    if guess==number:
        print("Congratulations! You have won the game!")
        break
        
#Tells the user if the guess is too high they need to guess lower
    elif guess < number:
        print("Unlucky! Try guessing higher.")
        
#Tells the user if the guess is too high they should guess lower  
    else:
        print("Unlucky! Try guessing lower")

#Tells the user how many attempts they have left
    print("Attempts remaining", attempts -i-1)

#Tells the user they have failed and gives them the correct number
else:
    print("Game over! Better luck next time.")
    print("The correct number was", number)
            








