def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def main():
    score_number = int(input("Enter the score: "))
    result = letter_grade(score_number)
    print(f"Score {score_number}: Grade {result}")

main()