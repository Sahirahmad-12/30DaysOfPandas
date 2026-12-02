
import pandas as pd

def valid_emails(users: pd.DataFrame) -> pd.DataFrame:

    pattern = r'^[A-Za-z][A-Za-z0-9_.-]*@leetcode\.com$'

    return users[users['mail'].str.match(pattern, na=False)]


# Sample input
data = {
    'user_id': [1, 2, 3, 4, 5, 6, 7],
    'name': [
        'Winston', 'Jonathan', 'Annabelle',
        'Sally', 'Marwan', 'David', 'Shapiro'
    ],
    'mail': [
        'winston@leetcode.com',
        'jonathanisgreat',
        'bella-@leetcode.com',
        'sally.come@leetcode.com',
        'quarz#2020@leetcode.com',
        'david69@gmail.com',
        '.shapo@leetcode.com'
    ]
}

users = pd.DataFrame(data)

# Call function
result = valid_emails(users)

print(result)
