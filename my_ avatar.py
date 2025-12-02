def avatar(query, default):
    question = input(f"{query}?: ")
    if question == "":
        question == default
        print(f"You choose {default}")
    else:    
        print(f"You choose {question}") 

    eyes =avatar("What is the colour of your eyes", "brown")   
    hair =avatar("What is the lenght of your hair", "Male")