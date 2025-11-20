with open ("/home/unettr201/Work/Calc", 'r') as file:
    content = file.read()



operator_chosen = False


while(operator_chosen == False):
    operator = input("Please enter an operator (+, -, x or /):").strip()

    if operator in ["+", "-", "x", "/"]:
        operator_chosen = True
    else:
        print("Operator invalid. Please choose from +, -, x or /")
        
first_number_input = input("Please enter the first number:").strip()
second_number_input = input("Please enter the second number:").strip()

first_number = float(first_number_input)
second_number = float(second_number_input)

if operator == "+":
    total_number = first_number + second_number
elif operator == "x":
    total_number = first_number * second_number
elif operator == "/":
    total_number = first_number / second_number
elif operator == "-":
    total_number = first_number - second_number
else:
    total_number = "Invalid op"

print(f"You entered: {total_number}")