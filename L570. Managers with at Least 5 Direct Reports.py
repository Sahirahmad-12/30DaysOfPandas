
import pandas as pd

employee = pd.DataFrame({
    'id': [101, 102, 103, 104, 105, 106],
    'name': ['John', 'Dan', 'James', 'Amy', 'Anne', 'Ron'],
    'department': ['A', 'A', 'A', 'A', 'A', 'B'],
    'managerId': [None, 101, 101, 101, 101, 101]
})


def find_managers(employee):

    manager_count = employee.groupby('managerId').size().reset_index(name='count')

    manager_count = manager_count[
        manager_count['count'] >= 5
    ]

    result = employee[
        employee['id'].isin(manager_count['managerId'])
    ]

    return result[['name']]


print(find_managers(employee))
