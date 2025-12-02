import random

colorlist =["yellow", "black", "orange", "purple", "blue", "red", "violet", "gold",]

guesses =0


while True:
     app_guess = random.choice(colorlist) 
     my_guess = input("I just thought of a color, guess what it is?: ").lower()

     if guesses > 3:
        print("You have exhausted your guess. Bye.")
        break
     if my_guess ==app_guess:
        print(f"Correct. I guessed {app_guess}. You are a genius you got with {guesses} guesse(s)")
        break
     else:
        print("wrong answer try again.")
        guesses +=1
        continue
print("Game over!!")            
      