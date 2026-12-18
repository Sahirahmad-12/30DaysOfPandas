
# Employees table
employees = [
    [1, "Alice"],
    [7, "Bob"],
    [11, "Meir"],
    [90, "Winston"],
    [3, "Jonathan"]
]

# EmployeeUNI table
employee_uni = [
    [3, 1],
    [11, 2],
    [90, 3]
]

def replace_employee_id(employees, employee_uni):

    # Create dictionary for unique IDs
    unique_map = {}

    for id, unique_id in employee_uni:
        unique_map[id] = unique_id

    # Print output
    print("unique_id | name")
    print("----------------")

    for id, name in employees:

        # Get unique ID, otherwise None
        unique_id = unique_map.get(id, None)

        print(unique_id, "|", name)


# Function call
replace_employee_id(employees, employee_uni)
