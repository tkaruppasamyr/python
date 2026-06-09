import pandas as pd

product = pd.Series(['Laptop', 'Smartphone', 'Tablet'])
sales = pd.Series([1000, 500, 300])

#combine the two series into a DataFrame
df = pd.DataFrame({'Product_column': product, 'Sales_column': sales})
print(f"DataFrame: \n {df}")