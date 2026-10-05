employees = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Alex"},
    {"id": 3, "name": "David"}
]

employees.sort(key=lambda x: x["name"])

print(employees)

employee_len = lambda x : len(x)
print("finding length :",employee_len(employees))