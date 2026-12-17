# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<16}{self.department:<12}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)


def payroll_report(staff):
    print("\n" + "=" * 72)
    print(f"{'ID':<6}{'Name':<16}{'Dept':<12}{'Type':<18}{'Salary (Rs.)':>14}")
    print("=" * 72)
    total = 0
    for emp in staff:                      # polymorphic call
        sal = emp.calculate_salary()
        total += sal
        print(emp.display_info() + f"{sal:>14,.2f}")
    print("-" * 72)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<52}{total:>14,.2f}")


if __name__ == "__main__":
    staff = [
        FullTimeEmployee("E101", "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
        FullTimeEmployee("E102", "Prof. Verma", "CSE", 75000, 25, 12, 8000),
        PartTimeEmployee("E201", "Neha Singh", "Maths", 800, 60),
        PartTimeEmployee("E202", "Rohit Jain", "English", 700, 45),
        Intern("I301", "Ayesha Khan", "CSE", 12000, 90),
        Intern("I302", "Karan Mehta", "Admin", 10000, 75),
    ]
    payroll_report(staff)
