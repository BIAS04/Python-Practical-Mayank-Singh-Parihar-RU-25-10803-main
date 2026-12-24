# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0  # Global operation counter

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = fibonacci(n - 1)
    next_value = 1 if len(sequence) == 1 else sequence[-1] + sequence[-2]
    sequence.append(next_value)
    return sequence

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}!"

def show_details(name, course):
    return f"Name: {name}, Course: {course}"

def count_operation():
    global operations
    operations += 1

def square_values(values):
    return list(map(lambda x: x ** 2, values))

def run_pipeline(values):
    cleaned = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive list sum and binary search")
    print("4. Default/keyword arguments and scope")
    print("5. Data transformation pipeline")
    print("0. Exit")

    choice = input("Choose: ").strip()
    if choice == "0":
        break
    elif choice == "1":
        try:
            n = int(input("How many Fibonacci terms? "))
            count_operation()
            print(fibonacci(n))
        except ValueError:
            print("Enter a valid integer.")
    elif choice == "2":
        try:
            n = int(input("Enter a non-negative integer: "))
            count_operation()
            print("Factorial:", factorial(n))
        except ValueError as error:
            print("Error:", error)
    elif choice == "3":
        try:
            values = list(map(int, input("Enter sorted integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
            target = int(input("Enter value to search: "))
            print("Index:", recursive_binary_search(values, target))
            count_operation()
        except ValueError:
            print("Enter integers only.")
    elif choice == "4":
        print(greet())  # Default argument
        name = input("Enter name: ")
        course = input("Enter course: ")
        print(show_details(course=course, name=name))  # Keyword arguments
        count_operation()
        print("Operations executed (global variable):", operations)
    elif choice == "5":
        try:
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned, evens, discounted, squared = run_pipeline(values)
            print("After removing negatives:", cleaned)
            print("Even values:", evens)
            print("10% discounted even values:", discounted)
            print("Squared even values:", squared)
            count_operation()
        except ValueError:
            print("Enter valid numbers.")
    else:
        print("Invalid choice.")
