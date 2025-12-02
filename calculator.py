# This is a simple arithemetic calculator app
num1 = int(input("Enter first number: "))

operator = input("Enter an arithemetic operator [+,-,/ * or %]")

num2 = int(input("Enter a second number: "))

if operator == "+": 
    print(f" {num1}+{num2}= {num1+num2}")
elif operator == "-":
    print(f" {num1} divided by {num2} = {num1*num2}")
elif operator == "*":
    print(f" {num1} multiplied by {num2} = {num1*num2}")
elif operator == "%":
    print(f" {num1} modulus {num2} = {num1%num2}")
else:
    print(f"please enter a valid operator")           