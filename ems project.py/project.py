class Employee:
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_details(self):
        print(f"ID: {self.employee_id}, Name: {self.name}", end="")

    def calculate_monthly_salary(self):
        raise NotImplementedError("Subclass must implement abstract method")


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, monthly_salary):
        super().__init__(employee_id, name)
        self.monthly_salary = monthly_salary

    def display_details(self):
        super().display_details()
        print(f", Type: Full-Time, Monthly Salary: ₹{self.monthly_salary}")

    def calculate_monthly_salary(self):
        return self.monthly_salary


class ContractEmployee(Employee):
    def __init__(self, employee_id, name, hourly_rate, hours_worked):
        super().__init__(employee_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def display_details(self):
        super().display_details()
        print(f", Type: Contract, Hourly Rate: ₹{self.hourly_rate}, Hours Worked: {self.hours_worked}")

    def calculate_monthly_salary(self):
        return self.hourly_rate * self.hours_worked


class EmployeeManager:
    def __init__(self):
        self.employees = {}

    def add_employee(self, employee):
        if employee.employee_id in self.employees:
            print(f"❌ Employee ID {employee.employee_id} already exists!")
            return
        self.employees[employee.employee_id] = employee
        print(f"✅ Employee {employee.name} (ID: {employee.employee_id}) added successfully.")

    def view_employee(self, employee_id):
        emp = self.employees.get(employee_id)
        if emp:
            print("\n=== Employee Details ===")
            emp.display_details()
            print(f" | Calculated Salary: ₹{emp.calculate_monthly_salary()}")
        else:
            print(f"❌ No employee found with ID: {employee_id}")

    def delete_employee(self, employee_id):
        if employee_id in self.employees:
            removed = self.employees.pop(employee_id)
            print(f"🗑️ Employee {removed.name} (ID: {employee_id}) deleted successfully.")
        else:
            print(f"❌ No employee found with ID: {employee_id}")

    def list_all_employees(self):
        if not self.employees:
            print("\n❌ No employees in the system.")
            return
        print("\n=== Employee Roster ===")
        for emp in self.employees.values():
            emp.display_details()
            print(f" | Calculated Salary: ₹{emp.calculate_monthly_salary()}")
        print("=======================")


def main():
    manager = EmployeeManager()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Full-Time Employee")
        print("2. Add Contract Employee")
        print("3. View Employee by ID")
        print("4. Delete Employee by ID")
        print("5. List All Employees")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            salary = float(input("Enter Monthly Salary: ₹"))
            emp = FullTimeEmployee(emp_id, name, salary)
            manager.add_employee(emp)

        elif choice == '2':
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            rate = float(input("Enter Hourly Rate: ₹"))
            hours = float(input("Enter Hours Worked: "))
            emp = ContractEmployee(emp_id, name, rate, hours)
            manager.add_employee(emp)

        elif choice == '3':
            emp_id = input("Enter Employee ID to view: ")
            manager.view_employee(emp_id)

        elif choice == '4':
            emp_id = input("Enter Employee ID to delete: ")
            manager.delete_employee(emp_id)

        elif choice == '5':
            manager.list_all_employees()

        elif choice == '6':
            print("👋 Exiting Employee Management System. Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()
