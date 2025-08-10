# Simple Calculator Program
# This program performs basic arithmetic operations: addition, subtraction, multiplication, and division.

while True:
    try: 
        a_input = input("Enter your first number (or type 'q' to exit): ")
        if a_input.lower() == 'q':
            print("Exiting calculator. Goodbye!")
            break
        a = int(a_input)

        b_input = input("Enter your second number (or type 'q' to exit): ")
        if b_input.lower() == 'q':
            print("Exiting calculator. Goodbye!")
            break
        b = int(b_input)

        print("What kind of operation do you want to perform?\nPress + for addition\nPress - for subtraction\nPress * for multiplication\nPress / for division\nType 'q' to exit\n")

        op = input("Enter your operation: ")
        if op.lower() == 'q':
            print("Exiting calculator. Goodbye!")
            break

        match op:
            case "+":
                print(f"The result of {a} + {b} is {a+b}")
            case "-":
                print(f"The result of {a} - {b} is {a-b}")
            case "*":
                print(f"The result of {a} * {b} is {a*b}")
            case "/":
                if b == 0:
                    print("Error: Division by zero is not allowed.")
                else:
                    print(f"The result of {a} / {b} is {a/b}")
            case _:
                print("Invalid operation. Please enter +, -, *, or /.")
    except ValueError:
        print("Invalid input. Please enter numbers or 'q' to exit.")
    except Exception as e:
        print(f"An error occurred: {e}")
# End of calculator program
# This program will continue to run until the user decides to exit by typing 'q'. 