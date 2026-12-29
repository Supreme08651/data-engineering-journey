plate = input("enter the plate: ")

if 2 <= len(plate) <= 6 and plate[0].isalpha() and plate[1].isalpha():
    valid = True
    seen_digit = False

    for char in plate:
        if not char.isalnum():
            valid = False
        elif char.isdigit():
            if not seen_digit:
                seen_digit = True
                if char == "0":
                    valid = False
        elif seen_digit:
            valid = False
            
    if valid:
        print("OK")
    else:
        print("INVALID")
else:
    print("INVALID")
