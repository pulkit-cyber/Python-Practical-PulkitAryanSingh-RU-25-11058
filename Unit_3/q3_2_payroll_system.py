# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 3
# Question    : 3.2 - University Employee & Payroll System


class Employee:
    role = "Employee"

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<7}{self.name:<18}{self.department:<14}"
              f"{self.role:<11}Rs. {self.calculate_salary():>11,.2f}")


class FullTimeEmployee(Employee):
    role = "Full-time"
    HRA_RATE = 0.20     # House Rent Allowance
    DA_RATE = 0.10      # Dearness Allowance

    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):                     # method overriding
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        super().display_info()
        print(f"       Base {self.base_salary:,.0f} + HRA {self.base_salary * self.HRA_RATE:,.0f}"
              f" + DA {self.base_salary * self.DA_RATE:,.0f} + Bonus {self.bonus:,.0f}")


class PartTimeEmployee(Employee):
    role = "Part-time"

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"       {self.hours_worked} hours x Rs. {self.hourly_rate:,.0f} per hour")


class Intern(Employee):
    role = "Intern"

    def __init__(self, emp_id, name, department, stipend, days_present, working_days):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.days_present = days_present
        self.working_days = working_days

    def calculate_salary(self):
        attendance_factor = self.days_present / self.working_days
        return self.base_salary * attendance_factor

    def display_info(self):
        super().display_info()
        print(f"       Stipend {self.base_salary:,.0f} x attendance "
              f"{self.days_present}/{self.working_days} days")


# Mixed objects stored in one list
employees = [
    FullTimeEmployee("E101", "Asha Verma", "Computer Sci", 60000, 5000),
    FullTimeEmployee("E102", "Rohit Mehra", "Mathematics", 52000, 3000),
    PartTimeEmployee("E201", "Neha Iyer", "Physics", 800, 45),
    PartTimeEmployee("E202", "Imran Khan", "English", 600, 38),
    Intern("I301", "Kavya Nair", "Computer Sci", 15000, 22, 24),
    Intern("I302", "Sahil Jain", "Library", 10000, 24, 24),
]

print("=" * 66)
print("MONTHLY PAYROLL REPORT".center(66))
print("=" * 66)
print(f"{'ID':<7}{'Name':<18}{'Department':<14}{'Type':<11}{'Net Salary':>15}")
print("-" * 66)

total_expenditure = 0
for employee in employees:
    employee.display_info()                 # polymorphism: each class behaves its own way
    total_expenditure += employee.calculate_salary()

print("-" * 66)
print(f"{'TOTAL EXPENDITURE':<50}Rs. {total_expenditure:>11,.2f}")
print("=" * 66)
