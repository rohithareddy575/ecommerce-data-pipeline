import pandas as pd

# Read data
df = pd.read_csv('data/orders.csv')

# Data quality check
if df.isnull().sum().any():
    print("Warning: Missing values detected")

# Transformations
df['order_date'] = pd.to_datetime(df['order_date'])
df['year'] = df['order_date'].dt.year

# Aggregation
result = df.groupby('customer_id')['order_amount'].sum().reset_index()

print("Transformation completed successfully. Aggregated output:")
print(result)

# Save output
result.to_csv('data/output.csv', index=False)
