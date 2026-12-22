def clean_name(raw):
    """Clean a messy player name: remove extra spaces, capitalize each word."""
    return raw.strip().title()


def position_name(code):
    """Turn a position code (GK/DEF/MID/FWD) into its full name."""
    cleaned = code.strip().upper()
    match cleaned:
        case "GK":
            return "Goalkeeper"
        case "DEF":
            return "Defender"
        case "MID":
            return "Midfielder"
        case "FWD":
            return "Forward"
        case _:
            return "Unknown"


def age_group(age):
    """Label a player's age group."""
    if age >= 30:
        return "Veteran"
    elif age >= 21:
        return "Prime age"
    else:
        return "Young talent"


def per_90(goals, assists, minutes):
    """Goals + assists produced every 90 minutes."""
    return (goals + assists) / minutes * 90


def rating(rate):
    """Rate a player based on goals + assists per 90."""
    if rate >= 0.7:
        return "World class 🌟"
    elif rate >= 0.4:
        return "Very good 👍"
    elif rate >= 0.2:
        return "Decent 🙂"
    else:
        return "Needs work 📉"


def verdict(rating_text, age):
    """Decide whether to sign the player."""
    if rating_text == "World class 🌟" and age < 30:
        return "SIGN HIM! ✅"
    elif rating_text == "Very good 👍":
        return "Consider 🤔"
    else:
        return "Pass ❌"


def main():
    raw_name = input("Player name: ")
    name = clean_name(raw_name)

    position_code = input("Position (GK/DEF/MID/FWD): ")
    position = position_name(position_code)

    age = int(input("Age: "))
    age_label = age_group(age)

    goals = int(input("Goals: "))
    assists = int(input("Assists: "))
    minutes = int(input("Minutes played: "))
    rate = per_90(goals, assists, minutes)
    player_rating = rating(rate)

    value = float(input("Market value (€): "))
    decision = verdict(player_rating, age)

    print("==============================")
    print("     SCOUTING REPORT")
    print("==============================")
    print(f"Player:     {name}")
    print(f"Position:   {position}")
    print(f"Age:        {age} ({age_label})")
    print("------------------------------")
    print(f"G+A per 90: {rate:.2f}")
    print(f"Rating:     {player_rating}")
    print("------------------------------")
    print(f"Value:      €{value:,.2f}")
    print(f"Verdict:    {decision}")
    print("==============================")


if __name__ == "__main__":
    main()