# Unit 1: Python Fundamentals, Strings & Tuples 

# Question 1.1 :- Build a multi-option console program using while , for ,
# and if-elif-else that accepts numeric input (with explicit
# type casting and validation) to perform: (a) Prime factors &
# prime check, (b) Armstrong & Palindrome verification, (c)
# GCD/LCM calculation using operators, and (d) A nested-loop
# numeric pyramid pattern. Use continue to re-prompt
# invalid choices, pass as a placeholder for a future option,
# and break to exit

# code 
while True:
    print("\n1. Prime Check")
    print("2. Armstrong Number")
    print("3. Palindrome Number")
    print("4. GCD and LCM")
    print("5. Number Pyramid")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        if n > 1:
            for i in range(2, n):
                if n % i == 0:
                    print("Not Prime")
                    break
            else:
                print("Prime Number")
        else:
            print("Not Prime")

    elif choice == 2:
        n = int(input("Enter number: "))
        temp = n
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** len(str(n))
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong")

    elif choice == 3:
        n = input("Enter number: ")
        if n == n[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif choice == 4:
        import math
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 5:
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 6:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")
        continue



# Question 1.2 :- Accept a multi-word paragraph and a candidate password.
# Using string slicing and built-in string methods, generate a
# report showing: word/sentence count, character breakdown
# (uppercase, lowercase, digits, special symbols, spaces),
# palindrome words, reversed words, and a masked preview
# (e.g., email/phone masking). Evaluate the password against
# 5 security rules (length ≥ 10, mixed case, digit, symbol, no
# spaces) and assign a strength score out of 5

# code
text = input("Enter a paragraph: ")
password = input("Enter password: ")

words = text.split()

print("Word Count:", len(words))
print("Sentence Count:", text.count('.') + text.count('!') + text.count('?'))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", text.count(' '))
print("Special Symbols:", sum(not c.isalnum() and not c.isspace() for c in text))

print("\nPalindrome Words:")
for word in words:
    clean = word.strip(".,!?").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nMasked Preview:")
print(text[:3] + "*" * max(0, len(text)-3))

score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("Password Strength:", score, "/5")
