 #while loop

# i = 1
# while i < 3:
#     print("meow")
#     i += 1

#for loop
 
# for i in range(3):
#     print("meow")

# word = input("Enter the word: ")

# for i in range(10):
#     print(word)

# while True:
#     n = int(input("What's n? "))
#     if n < 0:
#         continue
#     else:
#         break

# for i in range(n):
#     print("meow")

# while True:
#     n = int(input("What's the number? "))
#     if 0 <= n <= 100:
#         break

# for i in range(n // 10):
#     print("*")

# print(f"Score saved: {n}")

# def main():
#     number = get_number()
#     meow(number)


# def get_number():
#     while True:
#         n = int(input("What's n? "))
#         if n > 0:
#             break
#     return n

# def meow(n):
#     for i in range(n):
#         print("meow")

# main()

# students = ["Supreme", "Bibek", "Sugam"]

# for s in students:
#     print(s)

# foods = ["Momo", "Pizza", "Burger", "Chowmein"]

# for f in foods:
#     print(f"Food: {f}")

# for f in foods:
#     if f.lower().startswith("p"):
#         print(f"Starts with p: {f}")

# test_scores = [45,80,92,67,88]

# for ts in test_scores:
#     print(f"Score: {ts}")

# for ts in test_scores:
#     if ts >= 70:
#         print(f"Score: {ts}")



# students = {
#     "Supreme": "Gatthaghar",
#     "Shristi": "Thimi",
#     "Bibek": "Gatthaghar",
#     "Sugam": "Boudha",
#     "Babina": "Gaushala"
# }

# for s in students:
#     print(s, students[s], sep=": ")

students = [
    {"name": "Supreme", "house": "gtthr", "position": "rw"},
    {"name": "Mohit", "house": "anmgr", "position": "rb"},
    {"name": "Sujan", "house": "anmgr", "position": "gk"},
    {"name":"Rajan", "house": "anmgr", "position": None}
]

for s in students:
    print(s["name"], s["house"], s["position"], sep=": ")