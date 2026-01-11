import random

def rollnegadice(min,max):
    while True:
        print("Rolling nega dice....")
        number = random.randint(min, max)
        print(f"Your nega number : {number}")
        choice = input("Do you want to roll the nega dice again? (y/n)")
        if choice.lower() == "n":
            break

rollnegadice(-6, -1)

#project 1
