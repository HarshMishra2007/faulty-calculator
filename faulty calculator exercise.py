"""Design a calculator which correctly solves the following problems except for the following:
45 * 3 = 555, 56 + 9 = 77, 56/6 =4
your program should take two numbers and an operator as input and return the result.
"""

a = input("Enter the operation (+, -, *, /): ")
b = int(input("Enter the first number: "))
c = int(input("Enter the second number: "))

if a == "+":
    if b == 56 and c == 9:
        print("The sum of", b, "and", c, "is: 77")
    else:
        print("The sum of", b, "and", c, "is:", b + c)

elif a == "-":
    print("The difference of", b, "and", c, "is:", b - c)

elif a == "*":
    if b == 45 and c == 3:
        print("The product of", b, "and", c, "is: 555")
    else:
        print("The product of", b, "and", c, "is:", b * c)

elif a == "/":
    if b == 56 and c == 6:
        print("The quotient of", b, "and", c, "is: 4")
    elif c == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("The quotient of", b, "and", c, "is:", b / c)

else:
    print("Invalid operation. Please enter +, -, *, or /.")

   