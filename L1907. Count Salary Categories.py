
import pandas as pd

def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:

    low = (accounts['income'] < 20000).sum()

    average = ((accounts['income'] >= 20000) &
               (accounts['income'] <= 50000)).sum()

    high = (accounts['income'] > 50000).sum()

    result = pd.DataFrame({
        'category': ['Low Salary', 'Average Salary', 'High Salary'],
        'accounts_count': [low, average, high]
    })

    return result


# Test Case
accounts = pd.DataFrame({
    'account_id': [3, 2, 8, 6],
    'income': [108939, 12747, 87709, 91796]
})

print(count_salary_categories(accounts))
