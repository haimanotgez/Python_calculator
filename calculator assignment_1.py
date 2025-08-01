# Get user input for the first number
first_input = input("Please enter the first number: ")
user_number = float(first_input)

# Get user input for the second number
second_input = input("Please enter the second number: ")
user_number2 = float(second_input)

# Get the operation
operation = input("Enter the operation (/, *, + or -): ")

# Perform the operation
if operation == "+":
    result = user_number + user_number2
elif operation == "-":
    result = user_number - user_number2
elif operation == "*":
    result = user_number * user_number2
elif operation == "/":
    if user_number2 != 0:
        result = user_number / user_number2
    else:
        result = "Cannot divide by zero"
else:
    result = "You have entered an invalid operation"

print(f"The result is {result}")
