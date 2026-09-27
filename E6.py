import pandas as pd
df = pd.read_csv(r"\\wsl.localhost\Ubuntu\home\kushw_sarthak\25EC01041\LAB 2\MOSFET_ID_VDS.csv")
print(df)
print(df.columns)
print(df.shape)
print(df.describe())