# x = int(input("x = "))
# y = int(input("y = "))

# # if x < y:
#     print("x is less than y")
# elif x > y:
#     print("x is greater than y")
# else:
#     print("x is equal to y")

# if x == y:
#     print("x is equal to y")
# else:
#     print("x is not equal to y")

# score = int(input("Score: "))


# if score >= 90: 
#     print("Grade: A")
# elif score >=80:
#     print("Grade: B")
# elif score >= 70:
#     print("Grade: C")
# elif score >=60:
#     print("Grade: D")
# else:
#     print("Grdae: F")

# x = int(input("What's x? "))

# if x % 2 == 0:
#     print("even")
# else:
#     print("Odd")

# def main():
#     x = int(input("What's x? "))
#     if is_even(x):
#         print("Even")
#     else:
#         print("Odd")

# def is_even(n):
#     return n % 2 == 0

# main()

name = input("What's your name? ")

match name:
    case "Bibek" | "Sugam" | "Shristi":
        print("Gryffindor")
    case "Babina":
        print("Haijo")
    case _:
        print("Who? ")
