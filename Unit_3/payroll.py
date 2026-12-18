class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<10}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = 0.20 * base_salary
        self.da = 0.10 * base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return super().display_info() + f"{'Full-Time':<12}"

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{'Part-Time':<12}"

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"{'Intern':<12}"

employees = [
    FullTimeEmployee(101, "Amit",   "CSE",   50000, bonus=5000),
    FullTimeEmployee(102, "Neha",   "Maths", 45000, bonus=3000),
    PartTimeEmployee(201, "Rohan",  "Physics", 500, 80),
    PartTimeEmployee(202, "Sneha",  "CSE",     600, 60),
    Intern(301, "Karan", "CSE",  15000, 95),
    Intern(302, "Divya", "Maths", 12000, 75),
]

print("=" * 55)
print("        UNIVERSITY MONTHLY PAYROLL REPORT")
print("=" * 55)
print(f"{'ID':<6}{'Name':<12}{'Dept':<10}{'Type':<12}{'Salary':>12}")
print("-" * 55)
total = 0
for emp in employees:                           # polymorphism
    sal = emp.calculate_salary()
    total += sal
    print(f"{emp.display_info()}{sal:>12,.2f}")
print("-" * 55)
print(f"{'TOTAL EXPENDITURE':<40}{total:>12,.2f}")