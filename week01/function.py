
# # # # # def goal_celebration(scorer):
# # # # #     print("GOOOAALLL!")
# # # # #     print(f"{scorer} scores!")

# # # # # goal_celebration("Vini")
# # # # # goal_celebration("Mbappe")


# # # # def welcome(player):
# # # #     print(f"Welcome to Real Madrid, {player}!")

# # # # welcome("Vini")
# # # # welcome("Mbappe")
# # # # welcome("Bellingham")

# # # def player_stats(name, goals):
# # #     print(f"{name} has scored {goals} goals")

# # # player_stats("Vini", 12)
# # # player_stats("Mbappe", 31)
# # # player_stats("Bellingham", 9)

# # # def clean_name(raw_name):
# # #     clean = raw_name.strip().title()
# # #     print(clean)

# # # clean_name("    juDE beLLINGHAM   ")
# # # clean_name("vinicius junior    ")  
# # # clean_name("   KYLIAN MBAPPE")

# # # def scoreline(home, away, home_goals, away_goals):
# # #     print(f"{home} {home_goals}-{away_goals} {away}")

# # # home = input("Home Team: ")
# # # away = input("Away Team: ")
# # # home_goals = int(input("Home Goals: "))
# # # away_goals = int(input("Away Goals: "))

# # # scoreline(home, away, home_goals, away_goals)
 

# # # def add_goal(goals):
# # #     return(goals + 1)

# # # total = add_goal(3)
# # # print(total)

# # def goals_per_match(goals, matches):
# #     return goals / matches

# # vini = goals_per_match(24, 39)
# # mbappe = goals_per_match(31, 34)

# # print(f"Vini: {vini:.2f}")
# # print(f"Mbappe: {mbappe:.2f}")

# # difference = mbappe - vini
# # print(f"Mbappe scores {difference:.2f} more goals per match than Vini")


# def clean_name(raw_name):
#     return raw_name.strip().title()

# def goals_per_90(goals, minute):
#     return goals / minute * 90

# def make_report(name, rate):
#     return f"{name} scores {rate:.2f} goals per 90 minutes"

# player_name = input("Name: ")
# goals = int(input("Goals: "))
# minutes = int(input("Minutes: "))


# cleaned = clean_name(player_name)
# rate = goals_per_90(goals, minutes)
# report = make_report(cleaned, rate)
# print(report)

# def shout(name):
#     return  (f"{name.upper()} !!! ")

# players_name= input("Enter the name: ")
# loud_name = shout(players_name)
# print(loud_name)

# def points(wins, draws):
#     return wins *3 + draws

# wins = int(input("Num of wins: "))
# draws = int(input("Num of draws: "))

# total = points(wins,draws)
# print(f"Total Points: {total}")

# def goal_difference(scored, conceded):
#     return scored - conceded

# goals_scored = int(input("Goals Scored: "))
# goals_conceded = int(input("Goals conceded: "))

# difference = goal_difference(goals_scored, goals_conceded)
# print(f"Goal Difference: {difference}")

def points(wins, draws):
    return wins * 3 + draws

def table(team, pts):
    return f"{team}: {pts} points"

team = input("Team Name: ")
wins = int(input("Wins: "))
draws = int(input("Draws: "))

total = points(wins, draws)
row = table(team, total)
print(row)