import re

EMAIL_PATTERN = r"[\w.-]+@[\w-]+\.[a-zA-Z]{2,}"


class Employee:
    def __init__(self, name, emp_id, email, salary):
        if not name.strip():
            raise ValueError("Name cannot be empty")
        if emp_id <= 0:
            raise ValueError("Employee ID must be positive")
        if not re.fullmatch(EMAIL_PATTERN, email):
            raise ValueError("Invalid Email")

        self.name = name.strip()
        self.emp_id = emp_id
        self.email = email
        self.__salary = None
        self.salary = salary  # Triggers the setter validation

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            raise ValueError("Salary must be positive")

    def display(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.emp_id}")
        print(f"Email: {self.email}")
        print(f"Salary: {self.__salary:.2f}")


class Manager(Employee):
    BONUS_THRESHOLD = 50000

    def __init__(self, name, emp_id, email, salary, department):
        super().__init__(name, emp_id, email, salary)
        if not department.strip():
            raise ValueError("Department cannot be empty")
        self.department = department.strip()

    @staticmethod
    def check_bonus(salary):
        return salary >= Manager.BONUS_THRESHOLD

    def display(self):
        super().display()
        print(f"Department: {self.department}")


def main():
    try:
        name = input("Enter Name: ")
        emp_id = int(input("Enter Employee ID: "))
        email = input("Enter Email: ").strip()
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        m1 = Manager(name, emp_id, email, salary, department)
        print("\n--- Manager Details ---")
        m1.display()

        if Manager.check_bonus(m1.salary):
            print("Status: Eligible for bonus")
        else:
            print("Status: Not eligible for bonus")

    except ValueError as e:
        print("Error:", e)
    finally:
        print("Program Completed")


if __name__ == "__main__":
    main()