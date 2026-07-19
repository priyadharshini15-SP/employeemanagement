employees = []

def add_employee(emp_id, name, department):
    employees.append({
        "ID": emp_id,
        "Name": name,
        "Department": department
    })

def get_employee_count():
    return len(employees)

if __name__ == "__main__":

    add_employee(101,"Rahul","HR")
    add_employee(102,"Priya","IT")

    print("Employee Count:",get_employee_count())