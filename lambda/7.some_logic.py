print("========= Max salary Finding ================")

employees = [
    {"name": "John", "salary": 50000},
    {"name": "Alex", "salary": 70000},
    {"name": "David", "salary": 60000}
]

highest = max(employees, key=lambda x: x["salary"])

print(highest)
