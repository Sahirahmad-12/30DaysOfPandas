
import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:

    salaries = employee["salary"].drop_duplicates().sort_values(ascending=False)

    if len(salaries) < 2:
        return pd.DataFrame({"SecondHighestSalary": [None]})

    return pd.DataFrame({"SecondHighestSalary": [salaries.iloc[1]]})


# Test Case
employee = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "salary": [100, 200, 300, 300]
})

result = second_highest_salary(employee)

print(result)
