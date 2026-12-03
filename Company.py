from Employee import Employee


class Company:
    def __init__(self):
        self.__employees = []

    def add_employee(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("object must be an employee")

        for emp in self.__employees:
            if emp.employee_id == employee.employee_id:
                print("Employee ID already exists!")
                return

        self.__employees.append(employee)

    def remove_employee(self, employee_id):
        for emp in self.__employees:
            if emp.employee_id == employee_id:
                self.__employees.remove(emp)
                return
        print("no employee with that id")

    def show_all_employees(self):
        for emp in self.__employees:
            print(emp.get_details())

    def find_employee(self, employee_id):
        for emp in self.__employees:
            if emp.employee_id == employee_id:
                return emp
        return None

