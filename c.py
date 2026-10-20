operator = input("Please input a operator (+, -, *, /):")

num1 = float(input("Please input first number:"))
num2 = float(input("Please input second number:"))

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    print(num1 / num2)
else:
    print("That is not an accepted operator")