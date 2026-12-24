# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 3 | Question: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<15} {self.department:<15} Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee("E102", "Diya", "Accounts", 250, 60),
    Intern("E103", "Kabir", "HR", 10000, 0.90),
    FullTimeEmployee("E104", "Meera", "Science", 28000, 5600, 2800, 1500),
    PartTimeEmployee("E105", "Rohan", "IT", 300, 45)
]

print("========== MONTHLY PAYROLL REPORT ==========")
print(f"{'ID':<8} {'Name':<15} {'Department':<15} Salary")
print("-" * 60)
for employee in employees:
    employee.display_info()  # Polymorphism: correct subclass method is called.

total_expenditure = sum(employee.calculate_salary() for employee in employees)
print("-" * 60)
print(f"Total monthly expenditure: Rs. {total_expenditure:.2f}")
