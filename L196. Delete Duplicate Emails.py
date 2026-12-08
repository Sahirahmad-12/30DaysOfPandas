
import pandas as pd

def delete_duplicate_emails(person: pd.DataFrame) -> None:

    person.sort_values(by='id', inplace=True)

    person.drop_duplicates(
        subset=['email'],
        keep='first',
        inplace=True
    )


# Input Data
person = pd.DataFrame({
    'id': [1, 2, 3],
    'email': [
        'john@example.com',
        'bob@example.com',
        'john@example.com'
    ]
})

# Function Call
delete_duplicate_emails(person)

# Print Output
print(person)
