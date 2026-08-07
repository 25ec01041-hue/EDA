import pandas as pd
df = pd.read_csv("C:\\Users\\kushw\\AppData\\Local\\Temp\\a225cde0-8168-4e3a-956f-65b42cb80c20_Electrical Data.zip.Electrical Data.zip\\Electrical Data\\MOSFET_ID_VDS.csv")
print(df)
print(df.columns)
print(df.shape)
print(df.describe())