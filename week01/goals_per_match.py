players_name = input("Enter the players name? ").strip().title()
total_goals = int(input("Total goals? "))
matches_played = int(input("Total matches played? "))
minutes_played = int(input("Total minutes played? "))

minutes_per_goal = round(minutes_played / total_goals)
goals_per_match = round(total_goals / matches_played, 2)
print(f"{players_name}: {goals_per_match} goals per match")
print(f"{players_name} scores every {minutes_per_goal} minutes")
