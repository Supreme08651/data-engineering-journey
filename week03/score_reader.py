def result(home, away):
    if home > away:
        return "Home Win"
    elif home == away:
        return "Draw"
    else:
        return "Away"

def main():
    score = input("Enter the score: ")
    home, _, away = score.split()
    home_score = int(home)
    away_score = int(away)

    outcome = result(home_score, away_score)
    print(outcome)

main()


