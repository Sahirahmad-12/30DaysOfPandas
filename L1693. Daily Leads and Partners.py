
import pandas as pd

# Sample data
data = {
    'date_id': [
        '2020-12-8', '2020-12-8', '2020-12-8',
        '2020-12-7', '2020-12-7',
        '2020-12-8', '2020-12-8',
        '2020-12-7', '2020-12-7', '2020-12-7'
    ],
    'make_name': [
        'toyota', 'toyota', 'toyota',
        'toyota', 'toyota',
        'honda', 'honda',
        'honda', 'honda', 'honda'
    ],
    'lead_id': [0, 1, 1, 0, 0, 1, 2, 0, 1, 2],
    'partner_id': [1, 0, 2, 2, 1, 2, 1, 1, 2, 1]
}

# Create DataFrame
daily_sales = pd.DataFrame(data)

# Group and count unique values
def daily_leads_and_partners(daily_sales):

    result = daily_sales.groupby(
        ['date_id', 'make_name']
    ).agg(
        unique_leads=('lead_id', 'nunique'),
        unique_partners=('partner_id', 'nunique')
    ).reset_index()

    return result


# Call function
answer = daily_leads_and_partners(daily_sales)

print(answer)
