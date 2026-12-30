def points_for(goals_for, goals_against):
    """Return 3 for a win, 1 for a draw and 0 for a loss."""
    if goals_for > goals_against:
        return 3
    elif goals_for == goals_against:
        return 1
    else:
        return 0

def read_match(line):
    parts = line.split()
    home = parts[0]
    home_goals = int(parts[1])
    away = parts[4]
    away_goals = int(parts[3])
    return home, home_goals, away, away_goals

def update_table(table, line):
    home, home_goals, away, away_goals = read_match(line)
    table[home] = table.get(home, 0) + points_for(home_goals, away_goals)
    table[away] = table.get(away, 0) + points_for(away_goals, home_goals)

def main():
    matches = [
            "Arsenal 2 - 1 Chelsea",
            "Chelsea 1 - 1 Arsenal",
            "Arsenal 0 - 3 Spurs"
            ]
    table = {}

    for match in matches:
        update_table(table, match)

    standings = sorted(table.items(), key=lambda item: item[1], reverse=True)
    for team, points in standings:
        print(f"{team}: {points}")

    


main()
