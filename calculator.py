num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

print("First Number:", num1)
print("Second Number:", num2)

print("Choose an operation to perform")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter choice 1, 2, 3, or 4: ")

if choice == "1":
    print("Addition:", num1 + num2)

elif choice == "2":
    print("Subtraction:", num1 - num2)

elif choice == "3":
    print("Multiplication:", num1 * num2)

elif choice == "4":
    try:
        print("Division:", num1 / num2)

    except ZeroDivisionError:
        print("Cannot divide by zero")
else:
    print("Enter a valid choice")