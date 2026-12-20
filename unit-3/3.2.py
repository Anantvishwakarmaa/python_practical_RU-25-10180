# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary=0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 75 else self.attendance_pct / 100
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
        FullTimeEmployee("E102", "Prof. Iyer", "Computer", 75000, 25, 12, 8000),
        PartTimeEmployee("E201", "Neha Verma", "Maths", 800, 60),
        PartTimeEmployee("E202", "Arjun Rao", "Chemistry", 700, 45),
        Intern("E301", "Kiran Das", "Computer", 12000, 90),
        Intern("E302", "Pooja Nair", "Library", 10000, 60),
    ]

    print("=" * 66)
    print(f"{'MONTHLY PAYROLL REPORT':^66}")
    print("=" * 66)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary (Rs.)':>12}")
    print("-" * 66)
    total = 0
    for emp in staff:
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info()}{salary:>12,.2f}")
    print("-" * 66)
    print(f"{'TOTAL EXPENDITURE':<50}{total:>12,.2f}")
    print("=" * 66)


if __name__ == "__main__":
    main()