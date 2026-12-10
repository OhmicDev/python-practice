import random

runs = 0
again = "yes"

while runs < 5 and again == "yes":
    runs = runs + 1

    if random.randint(1, 2) == 1:
        print("Skipping this round!")
        continue

    first = int(input("Enter the first number: "))
    second = int(input("Enter the second number: "))

    print(f"{first} + {second} = {first + second}")

    again = input("Would you like to run the program again? (yes/no) ")

if runs == 5:
    print("I'm tired, goodbye")
else:
    print("Goodbye!")
