import re

class Employee:
    def __init__(self, name, emp_id, email, salary):
        self.name = name
        self.emp_id = emp_id

        if re.match(r'^[\w.-]+@[\w.-]+\.\w+$', email):
            self.email = email
        else:
            raise ValueError("Invalid Email")

        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            raise ValueError("Salary must be positive")

    def display(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Email:", self.email)
        print("Salary:", self.__salary)


class Manager(Employee):

    def __init__(self, name, emp_id, email, salary, department):
        super().__init__(name, emp_id, email, salary)
        self.department = department

    @staticmethod
    def check_bonus(salary):
        return salary >= 50000

    def display(self):
        super().display()
        print("Department:", self.department)


try:
    name = input("Enter Name: ")
    emp_id = int(input("Enter Employee ID: "))
    email = input("Enter Email: ")
    salary = float(input("Enter Salary: "))
    department = input("Enter Department: ")

    m1 = Manager(name, emp_id, email, salary, department)

    m1.display()

    print("Salary:", m1.get_salary())

    if m1.check_bonus(m1.get_salary()):
        print("Employee is eligible for bonus")
    else:
        print("Employee is not eligible for bonus")

except ValueError as e:
    print("Error:", e)

finally:
    print("Program Completed")