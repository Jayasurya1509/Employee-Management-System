
from employee import Employee
from file_handling import read_employees, save_employees
from exceptions import EmployeeNotFoundError, DuplicateEmployeeError, InvalidEmployeeDataError

def get_amount(prompt):
    try:
        value = float(input(prompt))
        if value < 0: raise InvalidEmployeeDataError("Enter positive amount")
        return value
    except ValueError:
        raise InvalidEmployeeDataError("Enter valid number")

def find_employee(emp_id):
    employees = read_employees()
    for emp in employees:
        if emp.emp_id == emp_id:
            return employees, emp
    raise EmployeeNotFoundError("Employee not found")

def add_employee():
    employees = read_employees()
    emp_id = input("Enter Employee ID: ")
    if any(e.emp_id == emp_id for e in employees):
        raise DuplicateEmployeeError("Employee already exists")
    name = input("Enter Name: ")
    designation = input("Enter Designation: ")
    basic = get_amount("Enter Basic Salary: ")
    allowance = get_amount("Enter Allowance: ")
    deductions = get_amount("Enter Deductions: ")
    employees.append(Employee(emp_id, name, designation, basic, allowance, deductions))
    save_employees(employees)
    print("Employee added successfully")

def view_employees():
    employees = read_employees()
    if not employees: print("No employee records found")
    for emp in employees:
        print("--------------------")
        emp.display_info()

def search_employee():
    _, emp = find_employee(input("Enter Employee ID: "))
    emp.display_info()

def update_employee():
    employees, emp = find_employee(input("Enter Employee ID: "))
    emp.name = input("Enter New Name: ")
    emp.designation = input("Enter New Designation: ")
    save_employees(employees)
    print("Employee updated successfully")

def delete_employee():
    employees, emp = find_employee(input("Enter Employee ID: "))
    employees.remove(emp)
    save_employees(employees)
    print("Employee deleted successfully")

def calculate_salary():
    _, emp = find_employee(input("Enter Employee ID: "))
    print("Net Salary:", emp.calculate_salary())

def main():
    while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee\n2. View All Employees\n3. Search Employee")
        print("4. Update Employee\n5. Delete Employee\n6. Calculate Salary\n7. Exit")
        choice = input("Enter your choice: ")
        try:
            actions = {"1": add_employee, "2": view_employees,
                       "3": search_employee, "4": update_employee,
                       "5": delete_employee, "6": calculate_salary}
            if choice == "7":
                print("Thank you for using Employee Management System")
                break
            elif choice in actions: actions[choice]()
            else: print("Invalid choice")
        except (EmployeeNotFoundError, DuplicateEmployeeError,
                InvalidEmployeeDataError) as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
