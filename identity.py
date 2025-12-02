
while True:
    name = input("Enter a name:").strip().title()
    if name != 'Daniel':
        print("I don't know this name!")
        continue
    else:
        print(f"Hello, " + str(name) )
        break