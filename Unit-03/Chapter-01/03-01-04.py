print("Tell me your favourite type of chicken over and over again.")
print("Type 'eggsit' when you want the questions to stop.")

while True:
    answer = input("Tell me your favourite type of chicken: ")

    if answer == "eggsit":
        print("Fine, you may go.")
        break

    print(f"{answer}? Interesting. Tell me again.")
