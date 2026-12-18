# home_goals = int(input("Home Goals: "))
# away_goals = int(input("Away Goals: "))

# if home_goals > away_goals:
#     print("Home team Wins!🏆")
# elif home_goals == away_goals:
#     print("It's a draw!🤝")
# else:
#     print("Away team wins!✈️")

def result(home, away):
    if home > away:
        return "Win"
    elif home == away:
        return "Draw"
    else:
        return "Loss"

def points_for(result):
    if result == "Win":
        return 3
    elif result == "Draw":
        return 1
    else:
        return 0

def main():
    home_goals = int(input("Home Goals: "))
    away_goals = int(input("Away Goals: "))
    outcome = result(home_goals, away_goals)
    points = points_for(outcome)
    print(f"{outcome} {points} points")

main()