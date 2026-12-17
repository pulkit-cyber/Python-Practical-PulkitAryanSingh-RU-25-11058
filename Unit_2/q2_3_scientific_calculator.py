# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 2
# Question    : 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""


history = []        # list of dictionaries, only valid calculations


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b                    # may raise ZeroDivisionError


def power(a, b):
    return math.pow(a, b)           # may raise OverflowError / ValueError


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Square root of a negative number is not real.")
    return math.sqrt(a)


def logarithm(a, base):
    if a <= 0 or base <= 0 or base == 1:
        raise ValueError("Logarithm needs number > 0 and base > 0 (base not 1).")
    return math.log(a, base)


def sine(degrees):
    return math.sin(math.radians(degrees))


def cosine(degrees):
    return math.cos(math.radians(degrees))


def tangent(degrees):
    if math.isclose(degrees % 180, 90):
        raise ValueError(f"tan is undefined at {degrees:g} degrees.")
    return math.tan(math.radians(degrees))


# choice: (name, input prompts, function)
OPERATIONS = {
    "1": ("add", ("First number", "Second number"), add),
    "2": ("subtract", ("First number", "Second number"), subtract),
    "3": ("multiply", ("First number", "Second number"), multiply),
    "4": ("divide", ("Dividend", "Divisor"), divide),
    "5": ("power", ("Base", "Exponent"), power),
    "6": ("sqrt", ("Number",), square_root),
    "7": ("log", ("Number", "Base"), logarithm),
    "8": ("sin", ("Angle in degrees",), sine),
    "9": ("cos", ("Angle in degrees",), cosine),
    "10": ("tan", ("Angle in degrees",), tangent),
}


def read_number(label):
    value = float(input(f"{label}: "))      # raises ValueError for text
    if not math.isfinite(value):
        raise ValueError("Number must be finite.")
    return value


def show_history():
    if not history:
        print("No valid calculations yet.")
    for number, entry in enumerate(history, start=1):
        print(f"{number}. {entry['expression']} = {entry['result']:.10g}")


while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    for key, (name, _, _) in OPERATIONS.items():
        print(f"{key}. {name}")
    print("h. History    0. Exit")
    choice = input("Enter your choice: ").strip().lower()

    if choice == "0":
        break
    if choice == "h":
        show_history()
        continue
    if choice not in OPERATIONS:
        print("Invalid choice.")
        continue

    name, labels, function = OPERATIONS[choice]
    status = "FAILED"
    try:
        values = [read_number(label) for label in labels]
        result = function(*values)
        if not math.isfinite(result):
            raise OverflowError
    except NegativeSqrtError as error:
        print("Error:", error)
    except ZeroDivisionError:
        print("Error: cannot divide by zero.")
    except OverflowError:
        print("Error: the result is too large.")
    except ValueError as error:
        print("Error: invalid value -", error)
    else:
        result = round(result, 10)          # removes tiny floating point noise
        expression = f"{name}({', '.join(f'{v:g}' for v in values)})"
        history.append({"expression": expression, "result": result})
        status = "SUCCESS"
        print(f"Result: {expression} = {result:.10g}")
    finally:
        print(f"[AUDIT] operation={name} status={status} valid_calculations={len(history)}")

print("\nFinal history:")
show_history()
