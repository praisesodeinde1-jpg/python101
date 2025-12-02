import random as r

def  q_runner(question, answer):
    user_input = input(f"{question}?").title()
    if user_input == answer:
        print(f"correct. The answer is {answer}.")
        return 10
    else:
        print(f"{user_input}is wrong. The answer is{answer}")
        return 0
    

def run_quiz():
    questions = [("What is capotal of France","Paris"),
    ("Who wrote 'Romeo and Jullet'", "Shakespeare"),
    ("What is the smallest prime number", "2"),
    ("Which planet is known as the red planet", "Mars"),
    ("What gas do plants absorb from the atmosphere", "carbon dioxide"),
    ("What progamming is popular for data science", "Python"),
    ("What is the capital of lagos Nigeria called", "Ikeja")]  

    r.shuffle(questions) 

   
    total_score =0
    for num, (q,a) in enumerate(questions,1): 
        print(f"Question {num}.")
        my_score = q_runner(q,a)
        total_score+= my_score
    
    total_mark =len(questions)*10   
    print(f"You have finished the quiz\nYou scored {total_score}/{total_mark}")

    pass_mark = total_mark // 2

    if total_score >=pass_mark:
        grade = "Pass"
    else:
        grade = "Fail"
    print(f"Your grade is {grade}.")


run_quiz()        


