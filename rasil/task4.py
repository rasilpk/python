# 1. 
num = int(input("Enter a number: "))
print("Even" if num % 2 == 0 else "Odd")


# 2. 
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
print("Largest:", max(a, b, c))


# 3. 
numbers = list(map(int, input("\nEnter numbers separated by space: ").split()))
print("Sum:", sum(numbers))


# 4. 
print("Even numbers:", [n for n in numbers if n % 2 == 0])


# 5.
text = input("\nEnter a string: ")
print("Length:", len(text))


# 6. 
print("Uppercase:", text.upper())


# 7. 
num = int(input("\nEnter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 8. 
num = int(input("\nEnter a number: "))
print(num % 3 == 0 and num % 5 == 0)


# 9. 
numbers = list(map(int, input("\nEnter numbers separated by space: ").split()))
print("Maximum:", max(numbers))


# 10.
marks = int(input("\nEnter marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# 11. 
price = float(input("\nEnter price: "))
print("Discounted Price:", price - price * 0.10)


# 12. 
numbers = list(map(int, input("\nEnter numbers separated by space: ").split()))
even = odd = 0
for n in numbers:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even:", even, "Odd:", odd)


# 13. 
c = float(input("\nEnter temperature in Celsius: "))
print("Fahrenheit:", (c * 9/5) + 32)