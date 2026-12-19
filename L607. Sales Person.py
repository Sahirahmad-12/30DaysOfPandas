
import pandas as pd

sales_person = pd.DataFrame({
    'sales_id': [1, 2, 3, 4, 5],
    'name': ['John', 'Amy', 'Mark', 'Pam', 'Alex'],
    'salary': [100000, 12000, 65000, 25000, 5000],
    'commission_rate': [6, 5, 12, 25, 10],
    'hire_date': ['2006-04-01', '2010-05-01',
                  '2008-12-25', '2005-01-01', '2007-02-03']
})

company = pd.DataFrame({
    'com_id': [1, 2, 3, 4],
    'name': ['RED', 'ORANGE', 'YELLOW', 'GREEN'],
    'city': ['Boston', 'New York', 'Boston', 'Austin']
})

orders = pd.DataFrame({
    'order_id': [1, 2, 3, 4],
    'com_id': [3, 4, 1, 1],
    'sales_id': [4, 5, 1, 4],
    'amount': [10000, 5000, 50000, 25000]
})


def find_sales_person(sales_person, company, orders):

    red_id = company[
        company['name'] == 'RED'
    ]['com_id']

    red_sales = orders[
        orders['com_id'].isin(red_id)
    ]['sales_id']

    result = sales_person[
        ~sales_person['sales_id'].isin(red_sales)
    ]

    return result[['name']]


print(find_sales_person(sales_person, company, orders))
