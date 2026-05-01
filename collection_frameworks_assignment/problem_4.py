from collections import defaultdict


def group_employees_by_department(pairs):
    grouped = defaultdict(list)
    for department, employee in pairs:
        grouped[department].append(employee)
    return dict(grouped)

