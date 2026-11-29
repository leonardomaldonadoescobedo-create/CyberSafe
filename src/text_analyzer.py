def text_analyzer(weak, weak_text):
    text = input("\nEnter a text:")
    print(f"Characters: {len(text)}")

    words = text.split()
    print(f"words: {len(words)}")

    try:
        weak2 = 0

        letter_boolean = True
        uppercase_boolean = True
        lowercase_boolean = True
        digit_bolean = True
        flag_letter = False

        list_letters = [
             letter_boolean,
             uppercase_boolean,
             lowercase_boolean,
             digit_bolean,
             flag_letter
        ]

        if all(list_letters[0:4]):
            letter = sum(1 if i.isalpha() else 0  for i in text)
            uppercase = sum(1 if i.isupper() else 0 for i in text)
            lowercase = sum(1 if i.islower() else 0 for i in text)
            digit = sum(1 if i.isdigit() else 0  for i in text)

        if list_letters[4] == False:
             weak2 += 1
             weak += weak2
             weak_text.append(text)
             weak_text[3] = "WARNING"

        print(f"Letters: {letter}")
        print(f"Uppercase letters: {uppercase}")
        print(f"Lowercase letters: {lowercase}")
        print(f"Digit: {digit}")
    except Exception as e:
        print(f"Error detected: {e}")

    return weak