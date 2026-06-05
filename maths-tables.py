choice = input("Enter the number you want to print table for or press q to quit:")

while choice != "q":

  number = int(choice)

  for i in range(1,11):
      print (f"{number} x {i} = {number*i}")

  choice = input("Enter another number or press q to quit:")

print("User quit. Goodbye!")
