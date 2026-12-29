scores = {"Supreme": 85, "Bibek": 72, "Sugam": 91}

for name, score in scores.items():
    print(f"{name} scored {scores[score]}")

for score in scores:
    if scores[score] >= 80:
        print(f"{name} scored {scores[score]}")