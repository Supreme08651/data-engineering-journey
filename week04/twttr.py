word = input("Word: ")

result = ""
vowel = "aeiouAEIOU"

for letter in word:
    if letter not in vowel:
        result += letter

print(result)
