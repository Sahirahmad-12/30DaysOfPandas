
import pandas as pd

def rearrange_products_table(products: pd.DataFrame) -> pd.DataFrame:

    result = pd.melt(
        products,
        id_vars=['product_id'],
        value_vars=['store1', 'store2', 'store3'],
        var_name='store',
        value_name='price'
    )

    result = result.dropna(subset=['price'])

    return result


# Input Data
products = pd.DataFrame({
    'product_id': [0, 1],
    'store1': [95, 70],
    'store2': [100, None],
    'store3': [105, 80]
})

# Function Call
result = rearrange_products_table(products)

# Print Output
print(result.to_string(index=False))
