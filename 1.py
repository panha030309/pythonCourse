#ask the user to guess the number util they get it right
num1 = int(input("Guess the number between 1 and 100: "))
while num1 != 0:
    if num1 < 50:
        print("Too low, try again.")
        num1 = int(input("Guess the number between 1 and 100: "))
    elif num1 > 50:
        print("Too high, try again.")
        num1 = int(input("Guess the number between 1 and 100: "))
    else:
        print("Congratulations! You guessed the number.")
        break







import random
# random number for guessing 
number = random.randint(1, 100)

guess = int(input("Guess the number between 1 and 100: "))
count = 1
while guess != number: 
    if guess < number:
        print("Higher")
        print("Try again")
    else:
        print("Lower")
        print("Try again")
        guess = int(input("Guess the number between 1 and 100: "))
        count +=1 
print(f"Congratulations! You guessed the number {number} in {count} attempts.")
