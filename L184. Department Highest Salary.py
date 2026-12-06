
import pandas as pd

def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:

    # Merge Employee and Department tables
    df = employee.merge(
        department,
        left_on="departmentId",
        right_on="id",
        suffixes=("_emp", "_dept")
    )

    # Find maximum salary in each department
    max_salary = df.groupby("departmentId")["salary"].transform("max")

    # Filter employees having highest salary
    df = df[df["salary"] == max_salary]

    # Select required columns
    result = df[["name_dept", "name_emp", "salary"]]

    # Rename columns
    result.columns = ["Department", "Employee", "Salary"]

    return result


# -------------------------------
# Test the solution
# -------------------------------

employee = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "name": ["Joe", "Jim", "Henry", "Sam", "Max"],
    "salary": [70000, 90000, 80000, 60000, 90000],
    "departmentId": [1, 1, 2, 2, 1]
})

department = pd.DataFrame({
    "id": [1, 2],
    "name": ["IT", "Sales"]
})

answer = department_highest_salary(employee, department)

print(answer)
