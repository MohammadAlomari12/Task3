from Company import Company
from Employee import Employee
from Manager import Manager


def main():
    try:
        company = Company()
        emp1 = Employee("Ahmad", "E001", 800)
        emp2 = Employee("Sara", "E002", 1000)
        manager1 = Manager("Omar", "M001", 2000, "Engineering")
        company.add_employee(emp1)
        company.add_employee(emp2)
        company.add_employee(manager1)
        company.show_all_employees()
        manager1.give_raise(300)
        print(manager1.calculate_annual_salary())
        found = company.find_employee("E002")
        print(found.get_details() if found is not None else "Employee not found")
        company.remove_employee("E001")
        company.show_all_employees()
    except (ValueError, TypeError) as exc:
        print(f"error: {exc}")
        return 2

    return 0


if __name__ == "__main__":
    main()