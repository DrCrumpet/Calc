with open ("/home/unettr201/Work/Calc", 'r') as file:
    content = file.read().splitlines()

running_total = 0

for line in content:
    parts = line.strip().split()
    operator = (parts[1])
    num1 = float(parts[2])
    num2 = float(parts[3])


    if operator == "+":
        total_number = num1 + num2
    elif operator == "x":
        total_number = num1 * num2
    elif operator == "/":
        total_number = num1 / num2
    elif operator == "-":
        total_number = num1 - num2

    running_total += total_number


print(f"You entered: {running_total}")