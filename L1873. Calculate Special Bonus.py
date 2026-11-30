import pandas as pd

def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    employees["bonus"] = employees["salary"] * (
        (employees["employee_id"] % 2 == 1) &
        (~employees["name"].str.startswith("M"))
    )

    return employees[["employee_id", "bonus"]].sort_values("employee_id")

# Creating the Employees DataFrame
data = {
    "employee_id": [2, 3, 7, 8, 9],
    "name": ["Meir", "Michael", "Addilyn", "Juan", "Kannon"],
    "salary": [3000, 3800, 7400, 6100, 7700]
}

employees = pd.DataFrame(data)

# Calling the function
result = calculate_special_bonus(employees)

# Printing the result
print(result.to_string(index=False))