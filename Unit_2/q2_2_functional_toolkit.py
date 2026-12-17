# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 2
# Question    : 2.2 - Functional Data Pipeline & Recursive Toolkit

import math

total_operations = 0            # global variable


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def binary_search(numbers, target, low, high):
    """Return the index of target in a sorted list, or -1 if absent."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    if numbers[mid] < target:
        return binary_search(numbers, target, mid + 1, high)
    return binary_search(numbers, target, low, mid - 1)


# ---------- (b) Arguments and scope ----------
def make_bill(amount, tax_rate=18, discount=0):     # default arguments
    after_discount = amount - amount * discount / 100      # local variable
    return after_discount + after_discount * tax_rate / 100


def count_operation():
    global total_operations
    total_operations += 1


def show_scope():
    total_operations = 100      # local variable with the same name as the global
    print("Local total_operations  :", total_operations)
    print("Global total_operations :", globals()["total_operations"])


# ---------- (c) Data pipeline ----------
def run_pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared


# ---------- Input helpers ----------
def tidy(number):
    """Show 4.0 as 4."""
    return int(number) if number == int(number) else number


def read_number(prompt, low=-1e12, high=1e12):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if math.isfinite(value) and low <= value <= high:
            return tidy(value)
        print(f"Value must be between {low:g} and {high:g}.")


def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Value must be between {low} and {high}.")


def read_list():
    while True:
        parts = input("Enter numbers separated by spaces: ").replace(",", " ").split()
        try:
            values = [float(part) for part in parts]
        except ValueError:
            print("Only numbers are allowed.")
            continue
        if 0 < len(values) <= 500 and all(math.isfinite(v) and abs(v) <= 1e12 for v in values):
            return [tidy(v) for v in values]
        print("Enter 1 to 500 numbers, each between -1e12 and 1e12.")


# ---------- Menu ----------
while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci series      2. Factorial")
    print("3. Recursive list sum    4. Binary search")
    print("5. Bill calculator       6. Data pipeline")
    print("7. Scope and operation count")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "0":
        print("Total operations executed:", total_operations)
        break
    elif choice == "1":
        terms = read_int("How many terms (1-25)? ", 1, 25)
        print("Fibonacci:", [fibonacci(i) for i in range(terms)])
    elif choice == "2":
        n = read_int("Enter n (0-500): ", 0, 500)
        print(f"{n}! =", factorial(n))
    elif choice == "3":
        print("Sum =", tidy(recursive_sum(read_list())))
    elif choice == "4":
        values = sorted(read_list())
        target = read_number("Number to search: ")
        print("Sorted list:", values)
        position = binary_search(values, target, 0, len(values) - 1)
        if position >= 0:
            print("Found at index", position)
        else:
            print("Not found")
    elif choice == "5":
        amount = read_number("Bill amount: ", 0)
        discount = read_number("Discount % (0-100): ", 0, 100)
        print(f"Default arguments (18% tax, no discount): {make_bill(amount):.2f}")
        print(f"Keyword argument (with discount)        : {make_bill(amount, discount=discount):.2f}")
        print(f"All keywords, any order (5% tax)        : "
              f"{make_bill(discount=discount, tax_rate=5, amount=amount):.2f}")
    elif choice == "6":
        cleaned, evens, discounted, squared = run_pipeline(read_list())
        print("Negatives removed :", cleaned)
        print("Even numbers      :", evens)
        print("After 10% discount:", discounted)
        print("Squares of evens  :", squared)
    elif choice == "7":
        show_scope()
        continue                # viewing the count is not counted
    else:
        print("Invalid choice.")
        continue

    count_operation()
