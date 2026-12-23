
# Employee Management System
# Python OOP Project - OOP Wrapper

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = salary

    # Getter for Employee ID
    def get_employee_id(self):
        return self.__employee_id

    # Setter for Employee ID
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    # Getter for Salary
    def get_salary(self):
        return self.__salary

    # Setter for Salary
    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary cannot be negative.")

    # Display employee details
    def display(self):
        super().display()
        print("Employee ID:", self.__employee_id)
        print("Salary:", self.__salary)

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    # Method overriding
    def display(self):
        print("\nManager Details:")
        super().display()
        print("Department:", self.department)


class Developer(Employee):
    def __init__(self, name, age, employee_id, salary, language):
        super().__init__(name, age, employee_id, salary)
        self.language = language

    # Method overriding
    def display(self):
        print("\nDeveloper Details:")
        super().display()
        print("Programming Language:", self.language)


# Employee Management System
persons = []
employees = []


def create_person():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))

    person = Person(name, age)
    persons.append(person)

    print(f"\nPerson created with name: {name} and age: {age}.")


def create_employee():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")
    salary = float(input("Enter Salary: "))

    employee = Employee(name, age, employee_id, salary)
    employees.append(employee)

    print(f"\nEmployee created with name: {name}, age: {age}, "
          f"ID: {employee_id}, and salary: {salary}.")


def create_manager():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")
    salary = float(input("Enter Salary: "))
    department = input("Enter Department: ")

    manager = Manager(name, age, employee_id, salary, department)
    employees.append(manager)

    print(f"\nManager created with name: {name}, age: {age}, "
          f"ID: {employee_id}, salary: {salary}, "
          f"and department: {department}.")


def create_developer():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")
    salary = float(input("Enter Salary: "))
    language = input("Enter Programming Language: ")

    developer = Developer(name, age, employee_id, salary, language)
    employees.append(developer)

    print(f"\nDeveloper created with name: {name}, age: {age}, "
          f"ID: {employee_id}, salary: {salary}, "
          f"and language: {language}.")


def show_details():
    print("\nChoose details to show:")
    print("1. Person")
    print("2. Employee")
    print("3. Manager")
    print("4. Developer")

    choice = input("Enter your choice: ")

    if choice == "1":
        for person in persons:
            person.display()

    elif choice == "2":
        for employee in employees:
            if type(employee) == Employee:
                employee.display()

    elif choice == "3":
        for employee in employees:
            if isinstance(employee, Manager):
                employee.display()

    elif choice == "4":
        for employee in employees:
            if isinstance(employee, Developer):
                employee.display()

    else:
        print("Invalid choice.")


def find_employee(employee_id):
    for employee in employees:
        if employee.get_employee_id() == employee_id:
            return employee
    return None


def update_employee():
    employee_id = input("Enter Employee ID to update: ")
    employee = find_employee(employee_id)

    if employee is None:
        print("Employee not found.")
        return

    print("1. Update Salary")
    print("2. Update Employee ID")

    choice = input("Enter your choice: ")

    if choice == "1":
        salary = float(input("Enter New Salary: "))
        employee.set_salary(salary)
        print("Salary updated successfully.")

    elif choice == "2":
        new_id = input("Enter New Employee ID: ")
        employee.set_employee_id(new_id)
        print("Employee ID updated successfully.")

    else:
        print("Invalid choice.")


def remove_employee():
    employee_id = input("Enter Employee ID to remove: ")
    employee = find_employee(employee_id)

    if employee is None:
        print("Employee not found.")
    else:
        employees.remove(employee)
        print("Employee removed successfully.")


# Main Menu
print("--- Python OOP Project: Employee Management System ---")

while True:
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Create a Developer")
    print("5. Show Details")
    print("6. Update Employee")
    print("7. Remove Employee")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        create_person()

    elif choice == "2":
        create_employee()

    elif choice == "3":
        create_manager()

    elif choice == "4":
        create_developer()

    elif choice == "5":
        show_details()

    elif choice == "6":
        update_employee()

    elif choice == "7":
        remove_employee()

    elif choice == "8":
        print("\nExiting the system. All resources have been freed.")
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
