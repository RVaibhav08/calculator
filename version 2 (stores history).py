print("Welcome to the calculator in python")


while True:
    
    
    
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))


    operation = input(("What operation would you like to do?? "))

    if operation == '+':
        result = a+b
    elif operation == '-':
        result = a-b
    elif operation == '*':
        result = a*b
    elif operation == '/':
        result = a/b
    else:
        print("Operator Invalid")
        
    print(result)

    with open("History.txt", "a") as f:
        f.write(f"{a} {operation} {b} = {result}\n")
    f.close()
    
        
        

