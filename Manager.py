from Employee import Employee


class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department

    def get_details(self):
        return super().get_details() + f", Department: {self.department}"

    def give_raise(self, amount):
        if amount < 0:
            raise ValueError("bonus must be a positive number")
        self.salary += amount