
import pandas as pd

# Input data
orders = pd.DataFrame({
    'order_number': [1, 2, 3, 4],
    'customer_number': [1, 2, 3, 3]
})

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:

    counts = orders['customer_number'].value_counts()

    result = counts.idxmax()

    return pd.DataFrame({
        'customer_number': [result]
    })


# Function call
answer = largest_orders(orders)

print(answer)
