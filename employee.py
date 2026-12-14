
class Employee:

    def __init__(self, emp_id, name, designation,
                 basic_salary, allowance, deductions):

        self.emp_id = emp_id
        self.name = name
        self.designation = designation
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deductions = deductions

    def calculate_salary(self):
        return self.basic_salary + self.allowance - self.deductions

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Designation:", self.designation)
        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.allowance)
        print("Deductions:", self.deductions)
        print("Net Salary:", self.calculate_salary())

    def to_line(self):
        return f"{self.emp_id},{self.name},{self.designation},{self.basic_salary},{self.allowance},{self.deductions}\n"
