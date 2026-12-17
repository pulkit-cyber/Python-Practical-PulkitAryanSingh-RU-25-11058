# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 1
# Question    : 1.1 - Menu-Driven Number Theory & Pattern Suite

MAX_NUMBER = 10 ** 12   # upper limit so that trial division stays fast


def read_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)               # explicit type casting: str -> int
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please enter a number from {low} to {high}.")


def prime_factors(n):
    """Return the list of prime factors of n."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    """A number is Armstrong if the sum of (each digit ^ digit count) equals it."""
    digits = str(n)
    total = 0
    for digit in digits:
        total += int(digit) ** len(digits)
    return total == n


def find_gcd(a, b):
    """Euclidean algorithm using the modulus operator."""
    while b != 0:
        a, b = b, a % b
    return a


def print_pyramid(rows):
    """Numeric pyramid made with nested loops."""
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):           # increasing part
            print(j, end="")
        for j in range(i - 1, 0, -1):       # decreasing part
            print(j, end="")
        print()


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime check and prime factors")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. More features (coming soon)")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice not in ("0", "1", "2", "3", "4", "5"):
        print("Invalid choice. Try again.")
        continue                            # show the menu again

    if choice == "1":
        number = read_int("Enter a positive integer: ", 1, MAX_NUMBER)
        factors = prime_factors(number)
        if len(factors) == 1:
            print(f"{number} is a prime number.")
        else:
            print(f"{number} is not a prime number.")
        if factors:
            print("Prime factors:", " x ".join(str(f) for f in factors))
        else:
            print("1 has no prime factors.")

    elif choice == "2":
        number = read_int("Enter a non-negative integer: ", 0, MAX_NUMBER)
        print("Armstrong :", "Yes" if is_armstrong(number) else "No")
        print("Palindrome:", "Yes" if str(number) == str(number)[::-1] else "No")

    elif choice == "3":
        first = read_int("Enter first positive integer: ", 1, MAX_NUMBER)
        second = read_int("Enter second positive integer: ", 1, MAX_NUMBER)
        gcd = find_gcd(first, second)
        lcm = (first * second) // gcd
        print(f"GCD = {gcd}")
        print(f"LCM = {lcm}")

    elif choice == "4":
        rows = read_int("Enter number of rows (1-9): ", 1, 9)
        print_pyramid(rows)

    elif choice == "5":
        pass                                # placeholder for a future option
        print("This option will be added later.")

    else:
        print("Goodbye!")
        break
