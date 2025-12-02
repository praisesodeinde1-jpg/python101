from words import english, french, spanish


print("Welcome to the Tech Dictionary!")
print("*"*60)
print(f"Tech Dictionary gives you {len(english.words)} tech terms for free!")
print()
print("For English Press:1\nFor French press:2\nFor Spanish Press:3")
print("*"*60)
language = input("Choose Language: ")
while True:
    if language == '1':
        word = input("Enter an english tec word word: ").lower()
        if word in english.words:
            print(f"MEANING OF {word.upper()}:") 
            for n, i in enumerate(english.words[word],1):
                print(f"{n}.{i}")
        else:
            print(f"{word} is not in Tech Dictionary Yet. choose another word.")
            continue  
        another = input("Do you want to search another word?[y(YES), n (NO)]: ").lower()
        if another == 'y':
            continue
        elif another == 'n':
            print("Bye...")
            break
        else:
            print('invalid answer. Existing app..')


    elif language == '2':
        word = input("Enter a french tech word: ").lower()
    elif language =='3':
        word = input("Enter a spanish tech word: ").lowe()
    else:
        print("Tech Dictionary cannot process this request try again. Please type('1, 2, or 3')")
        break            