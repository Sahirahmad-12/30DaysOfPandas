
import pandas as pd

def fix_names(users: pd.DataFrame) -> pd.DataFrame:
    users['name'] = users['name'].str.capitalize()

    return users.sort_values(by='user_id')


# Driver code (for VS Code testing)
data = {
    'user_id': [2, 1],
    'name': ['bOB', 'aLice']
}

users = pd.DataFrame(data)

result = fix_names(users)

print(result.to_string(index=False))
