penalties = int(input("How many penalties? "))

penalty = 1
goals = 0

while penalty <= penalties:
    answer = input(f"Penalty {penalty}: did they score? (y/n) ").strip().lower()
    if answer == "y":
        goals += 1
        print("GOAL!")
    else:
        print("SAVED!")
    penalty += 1

print(f"They scored {goals} out of {penalties}!")
    

