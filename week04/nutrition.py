fruits = {
    "apple": 130, 
    "banana": 110,
    "orange": 80,
    "lemon": 15,
    "watermelon": 80,
    "strawberries": 50,
    "avocado": 50,
    "cantaloupe": 50,
    "grapefruit": 60,
    "grapes": 90,
    "honeydew melon": 50,
    "kiwifruit": 90,
    "lime": 20,
    "nectarine": 60,
    "peach": 60,
    "pear": 100,
    "pineapple": 50,
    "plums": 70,
    "sweet cherries": 100,
    "tangerine": 50,

    }

name = input("Enter the name of fruit: ").lower()

if name in fruits:
    print(f"Calories: {fruits[name]}")