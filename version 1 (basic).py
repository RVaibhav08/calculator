print("Welcome to the calculator in python")


a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))


operation = input(("What operation would you like to do?? "))

if operation == '+':
    print(a+b)
elif operation == '-':
    print(a-b)
elif operation == '*':
    print(a*b)
elif opearion == '/':
    print(a/b)
else:
    print("Operator Invalid")