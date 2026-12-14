
from employee import Employee

FILE_NAME = "employees.txt"


def read_employees():

    employees = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")

                emp = Employee(
                    data[0], data[1], data[2],
                    float(data[3]), float(data[4]),
                    float(data[5])
                )

                employees.append(emp)

    except FileNotFoundError:
        pass

    return employees


def save_employees(employees):

    with open(FILE_NAME, "w") as file:
        for emp in employees:
            file.write(emp.to_line())
