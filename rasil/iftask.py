# Calculator

s= int(input("Enter first number: "))
r =int(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")
if operator == "+":
    print("Result:", s + r)

elif operator == "-":
    print("Result:", s - r)

elif operator == "*":
    print("Result:", s * r)

elif operator =="/":
    print("result:", s / r)    

else:
    print("zero")