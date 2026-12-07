
import random
#Generate a random integer between 1 and 100
number = random.randint(1,100)

#Introduction for the user
print("Welcome to the number guessing game")
print("I have thought of a number between 1 and 100")
print("You have 5 attemps to guess my number")
print("Good luck!")

#Givves the user 5 attempts
for i in range (1,6):
    guess= input("Choose a number: ")

if guess==number:
    print("Congratulations! You have won the game!")
    elif guess < number:
        print("Unlucky! Try guessing higher.")
        else:
            print("Unlucky! Try guessing lower")
            








