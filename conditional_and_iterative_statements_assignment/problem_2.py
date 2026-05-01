def print_departments(departments=None):
    if departments is None:
        departments = ["HR", "Finance", "IT", "Sales"]
    for department in departments:
        print(department)

