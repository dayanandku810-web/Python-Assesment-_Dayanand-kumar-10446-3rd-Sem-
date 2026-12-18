#  Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return f"{self.emp_id} | {self.name} | {self.department} | Pay: {self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float,
                 hra: float, da: float, bonus: float = 0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id: str, name: str, department: str, stipend: float, attendance_factor: float):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = max(0.0, min(1.0, attendance_factor))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def main() -> None:
    staff: list[Employee] = [
        FullTimeEmployee("E101", "Dr. Rao", "CS", 60000, 12000, 8000, 5000),
        PartTimeEmployee("E102", "Anita", "Math", 800, 45),
        Intern("E103", "Kabir", "Lab", 15000, 0.9),
    ]

    print("--- Monthly Payroll Report ---")
    total_expenditure = 0.0
    for emp in staff:
        pay = emp.calculate_salary()
        total_expenditure += pay
        print(emp.display_info())
    print(f"Total Expenditure: {total_expenditure:.2f}")


if __name__ == "__main__":
    main()