# Unit 2: Python Collections, Modules & Functions
# Question 2.1 :- Split the program into a custom helper module
# ( billing_utils.py ) and a main driver script importing
# both your module and standard libraries ( math ,
# datetime ). Maintain store inventory in nested dictionaries
# ( code: {name, price, stock} ), manage cart items in a
# list, use set operations to track unique purchased
# categories and compare against promotional items, apply
# tiered discounts/GST, and print a timestamped invoice

# code
def calculate_bill(cart):
    total = 0

    for item in cart:
        total += item["price"] * item["quantity"]

    if total >= 5000:
        discount = total * 0.10
    elif total >= 2000:
        discount = total * 0.05
    else:
        discount = 0

    gst = (total - discount) * 0.18
    final = total - discount + gst

    return total, discount, gst, final



# Question 2.2 :- Create a menu-driven utility featuring: (a) recursive functions
# for Fibonacci sequence, factorial, and recursive list
# sum/binary search, (b) functions demonstrating default
# arguments, keyword arguments, and local vs. global
# scope tracking total operations executed, and (c) a data-
# transformation pipeline using lambda , filter() , and
# map() to clean negative numbers, extract evens, and
# compute discounted/squared values on a user-supplied list

# code
operations = 0

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

def binary_search(lst, target):
    if len(lst) == 0:
        return -1

    mid = len(lst) // 2

    if lst[mid] == target:
        return mid
    elif target < lst[mid]:
        return binary_search(lst[:mid], target)
    else:
        result = binary_search(lst[mid+1:], target)
        return -1 if result == -1 else mid + 1 + result

def add(a, b=10):
    global operations
    operations += 1
    return a + b

def student(name, age):
    print("Name:", name, "Age:", age)

while True:
    print("\n1. Factorial")
    print("2. Fibonacci")
    print("3. List Sum")
    print("4. Binary Search")
    print("5. Lambda Map Filter")
    print("6. Function Arguments and Scope")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        print(factorial(n))

    elif ch == 2:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")

    elif ch == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(lst))

    elif ch == 4:
        lst = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        target = int(input("Enter search number: "))
        print("Index:", binary_search(lst, target))

    elif ch == 5:
        lst = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, lst))
        even = list(filter(lambda x: x % 2 == 0, clean))
        result = list(map(lambda x: x ** 2, even))
        print("Clean:", clean)
        print("Even:", even)
        print("Squared:", result)

    elif ch == 6:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Sum:", add(a, b))
        student(age=20, name="Rahul")
        print("Operations:", operations)

    elif ch == 7:
        break

    else:
        print("Invalid Choice")
