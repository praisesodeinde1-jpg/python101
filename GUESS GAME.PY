import random

governor =["Tinubu", "sanwo olu", "peter obi", "jonathan",]

guesses =0

while True:
    governor = random.choice(governor)
    my_guess = input("I thought of a governor guess the bad governor?: ").lower()
    if guesses > 3:
        print("You have exhusted your guess. Bye.")
        break
    if my_guess ==governor:
        print(f"correct. I guessed {governor}. You are a good citizen you got it with {guesses} guesse(s) ")
        break
    else:
        print("Wrong answer try again.")
        guesses +=1
        continue
print("Game over!!")    

