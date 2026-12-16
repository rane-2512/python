import pandas as pd
df=pd.read_csv("sales.csv")
print(df)
print(df.head())  
print(df.tail())
print(df.shape)
print(df.info())
print(df.describe())
