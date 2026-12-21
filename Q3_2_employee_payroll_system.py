# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 3 - Object-Oriented Programming in Python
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
        return f"{self.emp_id:<7}{self.name:<20}{self.department:<14}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"HRA {self.hra_pct}% DA {self.da_pct}% Bonus {self.bonus}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{self.hours_worked} hrs @ {self.hourly_rate}/hr"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"Stipend {self.base_salary} @ {self.attendance_pct}% attendance"


def payroll_report(employees):
    print("\n" + "=" * 100)
    print(f"{'UNIVERSITY MONTHLY PAYROLL REPORT':^100}")
    print("=" * 100)
    print(f"{'ID':<7}{'Name':<20}{'Department':<14}{'Type':<18}{'Details':<30}{'Salary':>10}")
    print("-" * 100)
    total = 0
    for emp in employees:                       # polymorphic calls
        salary = emp.calculate_salary()
        total += salary
        info = emp.display_info()
        head, details = info[:59], info[59:]
        print(f"{head}{details:<30}{salary:>10,.2f}")
    print("-" * 100)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<89}{total:>10,.2f}")
    print("=" * 100)


def main():
    employees = [
        FullTimeEmployee("E001", "Dr. Anita Sharma", "Computer Sci", 60000, 20, 10, 5000),
        FullTimeEmployee("E002", "Prof. Rajesh Verma", "Mathematics", 75000, 25, 12, 8000),
        PartTimeEmployee("E003", "Suresh Patel", "Physics", 800, 60),
        PartTimeEmployee("E004", "Neha Singh", "English", 650, 45),
        Intern("E005", "Amit Kumar", "Computer Sci", 12000, 90),
        Intern("E006", "Pooja Yadav", "Admin", 10000, 75),
    ]
    payroll_report(employees)


if __name__ == "__main__":
    main()
