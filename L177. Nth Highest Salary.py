
import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:

    salaries = (
        employee["salary"]
        .drop_duplicates()
        .sort_values(ascending=False)
    )

    if len(salaries) < N:
        result = None
    else:
        result = salaries.iloc[N - 1]

    return pd.DataFrame({
        f"getNthHighestSalary({N})": [result]
    })


# Test Case 1
employee = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "salary": [100, 200, 300, 200]
})

N = 2

print(nth_highest_salary(employee, N))


# Test Case 2
employee2 = pd.DataFrame({
    "id": [1],
    "salary": [100]
})

N = 2

print(nth_highest_salary(employee2, N))
