# Basic python program to print multiplication table for a given number.
def print_table(number):
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


while True:
    choice = input("Enter the number you want to print table for or press q to quit: ")

    if choice.lower() == "q":
        break

    try:
        print_table(int(choice))
    except ValueError:
        print("Please enter a valid number or q to quit.")

print("User quit. Goodbye!")