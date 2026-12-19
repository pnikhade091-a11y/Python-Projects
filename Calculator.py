# -----------Building a simple calculator using python ----------

#History:

history = []

def calculator():   

#----------------Taking user input---------------

#-------Handing Invalid Input using try and except block----------

    try:

        num1 = float(input("Enter first number: "))

    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    operation = input("Select the Operation you want to perform (+, -, *, /): ")

    try:
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return
    
    if operation == '+':
        result = num1 + num2

    elif operation ==  '-':
        result = num1 - num2

    elif operation == '*':
        result = num1 * num2
    
    elif operation == '/':
        try:
            result = num1 / num2

        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
            return

    else:
        print("Invalid Expression")

    history.append((num1, operation, num2, result))
    print(f"Result: {result}")



#------------------Function to view history-----------------

def view_history():
    print("Calculation History:")
    for entry in history:
        num1, operation, num2, result = entry
        print(f"{num1} {operation} {num2} = {result}")



#------------------Function to clear history-----------------

def clear_history():
    history.clear()
    print("The history has been Deleted.")



#------------------Function to exit the calculator-----------------

def exit_calculator():
    print("Thank you for using the calculator. Goodbye!")
    exit()

#------------------User Choice------------------

while True:
    print("-----------------------------------------------")
    print("\n------Welcome to the Simple Calculator!------")
    print("-----------------------------------------------")
    print("1. Use calculator")
    print("2. View history")
    print("3. Clear history")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        calculator()
    elif choice == '2':
        view_history()
    elif choice == '3':
        clear_history()
    elif choice == '4':
        exit_calculator()
    else:
        print("Invalid choice. Please select a valid option.")

#------------------Code End Here------------------

