class Employee:
    def __init__(self, name, employee_id, salary):
        if salary < 0:
            raise ValueError("salary must be a positive number")

        self.name = name
        self.employee_id = employee_id
        self.Emp_ID = employee_id
        self.salary = salary

    def get_details(self):
        return f"Name: {self.name}, ID: {self.employee_id}, Salary: {self.salary}"

    def calculate_annual_salary(self):
        return self.salary * 12
    