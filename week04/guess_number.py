secret = 7
guess = int(input("Guess a number from 1 to 10: "))

while guess != secret:
    if guess > secret:
        print("High!")
    else:
        print("Low!")
    guess = int(input("Guess a number from 1 to 10: "))

print("You got it. ")