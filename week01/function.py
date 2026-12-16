# # ==========================================================
# # function.py
# # All my function practice from Week 1 (Dec 2026)
# #
# # HOW THIS FILE WORKS
# #   Part A = the "machines" (functions). Each one is built ONCE.
# #   Part B = the exercises. Each exercise USES some machines.
# #   Part C = main(). Change the number there to choose
# #            which exercise runs. No more commenting out code!
# #
# # Juice machine reminder:
# #   def      -> build the machine
# #   (x)      -> the input slot (parameter)
# #   return   -> the output tray (gives the value back, shows nothing)
# #   cup = machine(x)  -> use the machine and catch the result
# #   print(cup)        -> show it on the screen
# # ==========================================================


# # ==========================================================
# # PART A: THE MACHINES (functions)
# # ==========================================================

# # ---------- Machines that PRINT (shout it, can't keep it) ----------

# def goal_celebration(scorer):
#     print("GOOOAALLL!")
#     print(f"{scorer} scores!")


# def welcome_to_club(player):
#     print(f"Welcome to Real Madrid, {player}!")


# def player_stats(name, goals):
#     print(f"{name} has scored {goals} goals")


# def scoreline(home, away, home_goals, away_goals):
#     print(f"{home} {home_goals}-{away_goals} {away}")


# # ---------- Machines that RETURN (hand it back, you can keep it) ----------

# # Text machines
# def clean_name(raw_name):
#     return raw_name.strip().title()


# def shout(name):
#     return f"{name.upper()}!!!"


# def welcome(name):
#     return f"Welcome, {name}!"


# def celebrate(player):
#     return player + " scores!"


# def blend(fruit):
#     return fruit + " juice"


# def add_ice(drink):
#     return drink + " with ice"


# # Number machines
# def add_goal(goals):
#     return goals + 1


# def triple(number):
#     return number * 3


# def total_goals(league, cup):
#     return league + cup


# def points(wins, draws):
#     return wins * 3 + draws


# def goal_difference(scored, conceded):
#     return scored - conceded


# def goals_per_match(goals, matches):
#     return goals / matches


# def goals_per_90(goals, minutes):
#     return goals / minutes * 90


# def fee_per_year(fee, years):
#     return fee / years


# # Machines that turn a number into a sentence
# def goal_message(goals):
#     return f"{goals} goals this season!"


# def rate_message(rate):
#     return f"{rate:.2f} goals per match"


# def make_report(name, rate):
#     return f"{name} scores {rate:.2f} goals per 90 minutes"


# def table_row(team, pts):
#     return f"{team}: {pts} points"


# def format_money(amount):
#     return f"€{amount:,.2f}"


# # ==========================================================
# # PART B: THE EXERCISES
# # Each exercise uses the machines from Part A.
# # ==========================================================

# # ---------- Level 1: print machines ----------

# def exercise_01():
#     # Goal celebration, called twice
#     goal_celebration("Vini")
#     goal_celebration("Mbappe")


# def exercise_02():
#     # Welcome players (clean data in, function adds the punctuation)
#     welcome_to_club("Vini")
#     welcome_to_club("Mbappe")
#     welcome_to_club("Bellingham")


# def exercise_03():
#     # Two parameters: name and goals
#     player_stats("Vini", 12)
#     player_stats("Mbappe", 31)
#     player_stats("Bellingham", 9)


# def exercise_04():
#     # Scoreline from user input
#     home = input("Home team: ")
#     away = input("Away team: ")
#     home_goals = int(input("Home goals: "))
#     away_goals = int(input("Away goals: "))
#     scoreline(home, away, home_goals, away_goals)


# # ---------- Level 2: return + catch in a cup ----------

# def exercise_05():
#     # Clean messy names
#     print(clean_name("    juDE beLLINGHAM   "))
#     print(clean_name("vinicius junior    "))
#     print(clean_name("   KYLIAN MBAPPE"))


# def exercise_06():
#     # add_goal returns a number we can keep
#     total = add_goal(3)
#     print(total)


# def exercise_07():
#     # Compare two players using returned values
#     vini_rate = goals_per_match(24, 39)
#     mbappe_rate = goals_per_match(31, 34)
#     print(f"Vini: {vini_rate:.2f}")
#     print(f"Mbappe: {mbappe_rate:.2f}")

#     difference = mbappe_rate - vini_rate
#     print(f"Mbappe scores {difference:.2f} more goals per match than Vini")


# def exercise_08():
#     # Shout a name
#     raw_name = input("Enter the name: ")
#     loud_name = shout(raw_name)
#     print(loud_name)


# def exercise_09():
#     # League points from user input
#     wins = int(input("Wins: "))
#     draws = int(input("Draws: "))
#     total_points = points(wins, draws)
#     print(f"Total points: {total_points}")


# def exercise_10():
#     # Goal difference (try 20 scored, 35 conceded for a negative!)
#     goals_scored = int(input("Goals scored: "))
#     goals_conceded = int(input("Goals conceded: "))
#     difference = goal_difference(goals_scored, goals_conceded)
#     print(f"Goal difference: {difference}")


# # ---------- Level 3: the juice machine drills ----------

# def exercise_11():
#     juice = blend("mango")
#     print(juice)


# def exercise_12():
#     celebration = celebrate("Vini")
#     print(celebration)


# def exercise_13():
#     greeting = welcome("Bellingham")
#     print(greeting)


# def exercise_14():
#     tripled = triple(5)
#     print(tripled)


# def exercise_15():
#     season_goals = total_goals(24, 7)
#     print(season_goals)


# def exercise_16():
#     raw_name = input("Player's name: ")
#     player_name = clean_name(raw_name)
#     print(player_name)


# # ---------- Level 4: pouring one cup into another machine ----------

# def exercise_17():
#     # apple -> blend -> add_ice
#     juice = blend("apple")
#     cold_drink = add_ice(juice)
#     print(cold_drink)


# def exercise_18():
#     # clean_name -> celebrate
#     player_name = clean_name("   vINI jR   ")
#     celebration = celebrate(player_name)
#     print(celebration)


# def exercise_19():
#     # number -> sentence
#     season_goals = total_goals(24, 7)
#     message = goal_message(season_goals)
#     print(message)


# def exercise_20():
#     # user input -> rate -> message
#     goals = int(input("Goals: "))
#     matches = int(input("Matches: "))
#     rate = goals_per_match(goals, matches)
#     message = rate_message(rate)
#     print(message)


# def exercise_21():
#     # Player report pipeline: 3 machines
#     raw_name = input("Name: ")
#     goals = int(input("Goals: "))
#     minutes = int(input("Minutes: "))

#     player_name = clean_name(raw_name)
#     rate = goals_per_90(goals, minutes)
#     report = make_report(player_name, rate)
#     print(report)


# def exercise_22():
#     # League table pipeline: 3 machines, 2 cups into the last one
#     raw_team = input("Team name: ")
#     wins = int(input("Wins: "))
#     draws = int(input("Draws: "))

#     team_name = clean_name(raw_team)
#     total_points = points(wins, draws)
#     row = table_row(team_name, total_points)
#     print(row)


# def exercise_23():
#     # Transfer fee per year (float for money, it can have cents)
#     total_fee = float(input("Fee: "))
#     contract_years = int(input("Years: "))

#     yearly_fee = fee_per_year(total_fee, contract_years)
#     yearly_fee_text = format_money(yearly_fee)
#     print(f"Fee per year: {yearly_fee_text}")


# # ==========================================================
# # PART C: MAIN (the starting whistle)
# # ==========================================================

# def clean_name(raw):
#     return raw.strip().title()

# def celebrate(player):
#     return player + " scores!"

# def main():
#     raw_name = input("Player: ")
#     player_name = clean_name(raw_name)
#     celebration = celebrate(player_name)
#     print(celebration)

# main()


def points(wins, draws):
    return wins *3 + draws

def table_row(team, pts):
    return f"{team}: {pts} points"

def main():
    team= input("Team: ")
    wins = int(input("Wins: "))
    draws = int(input("Draws: "))
    total_pts = points(wins, draws)
    row = table_row(team, total_pts)
    print(row)

main()