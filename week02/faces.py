def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")

def main():
    text = input("Text: ")
    result = convert(text)
    print(result)

main()    