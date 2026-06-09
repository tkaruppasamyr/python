import pandas as pd

data = [1,2,3]
index_labels = ['a', 'b', 'c']
series = pd.Series(data, index=index_labels)
print(f"series data: \n {series}")