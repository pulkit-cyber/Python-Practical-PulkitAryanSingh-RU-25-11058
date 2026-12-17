# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 1
# Question    : 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Maths", "Physics", "English", "Python")   # each out of 100
PASS_MARK = 40


def read_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please enter a number from {low} to {high}.")


def read_name():
    while True:
        name = input("  Name: ").strip()
        if name:
            return name
        print("  Name cannot be empty.")


def letter_grade(percentage):
    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 55:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


# ---------- Input: build a nested tuple of tuples ----------
count = read_int("How many students? ", 1, 100)
students = ()

for index in range(1, count + 1):
    print(f"\nStudent {index}")
    while True:
        roll_no = read_int("  Roll number: ", 1, 10 ** 15)
        if roll_no not in tuple(record[0] for record in students):
            break
        print("  This roll number is already used.")
    name = read_name()
    marks = ()
    for subject in SUBJECTS:
        marks += (read_int(f"  {subject} marks (0-100): ", 0, 100),)
    students += ((roll_no, name, marks),)          # tuple packing

# ---------- Processing: unpack each record ----------
results = ()
for roll_no, name, marks in students:              # tuple unpacking
    total = sum(marks)
    percentage = total / len(SUBJECTS)
    results += ((roll_no, name, total, percentage, letter_grade(percentage)),)

ranked = tuple(sorted(results, key=lambda record: record[3], reverse=True))

# ---------- Report ----------
print("\n" + "=" * 58)
print("STUDENT GRADEBOOK".center(58))
print("=" * 58)
print(f"{'Roll No':<10}{'Name':<22}{'Total':>7}{'Percent':>10}{'Grade':>8}")
print("-" * 58)
for roll_no, name, total, percentage, grade in results:
    print(f"{roll_no:<10}{name[:20]:<22}{total:>7}{percentage:>9.2f}%{grade:>8}")
print("-" * 58)

best = ranked[0][3]
worst = ranked[-1][3]
print("Class topper  :", ", ".join(r[1] for r in ranked if r[3] == best), f"({best:.2f}%)")
print("Lowest scorer :", ", ".join(r[1] for r in ranked if r[3] == worst), f"({worst:.2f}%)")

print("\nSubject-wise averages:")
for position, subject in enumerate(SUBJECTS):
    subject_total = 0
    for _, _, marks in students:                   # nested loop
        subject_total += marks[position]
    print(f"  {subject:<10}: {subject_total / len(students):.2f}")

passed = 0
for _, _, marks in students:
    if all(mark >= PASS_MARK for mark in marks):
        passed += 1
print(f"\nStudents passing all subjects (>= {PASS_MARK}): {passed} of {len(students)}")

ranked_names = tuple(record[1] for record in ranked)
print("\nRanked tuple of names:", ranked_names)
for rank, (_, name, _, percentage, _) in enumerate(ranked, start=1):
    print(f"  {rank}. {name:<22}{percentage:>7.2f}%")
