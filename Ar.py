# Get two numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform operations
print("Addition =", num1 + num2)
print("Subtraction =", num1 - num2)
print("Multiplication =", num1 * num2)

# Check for division by zero
if num2 == 0:
    print("Error: Cannot divide by zero")
else:
    print("Division =", num1 / num2)
