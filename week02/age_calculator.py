def years_to_days(years):
    return years * 365

def days_to_hours(days):
    return days * 24

def hours_to_minutes(hours):
    return hours * 60

def minutes_to_seconds(minutes):
    return minutes * 60

def main():
    age = int(input("How old are you? "))
    days = years_to_days(age)
    hours = days_to_hours(days)
    minutes = hours_to_minutes(hours)
    seconds = minutes_to_seconds(minutes)
    print(f"You've lived about:\n{days:,} days\n{hours:,} hours\n{minutes:,} minutes\n{seconds:,} seconds")

main()