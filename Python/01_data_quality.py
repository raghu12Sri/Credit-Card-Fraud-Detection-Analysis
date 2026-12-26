import pandas as pd
from sqlalchemy import create_engine

# dataset loaction 
file_path = (r"C:\Users\336122\OneDrive - NTT DATA, Inc\Desktop\Projects\Credit Card Reward & benefit Abuse Detection\Data\creditcard.csv")

username = "postgres"
password = "postgres"
host = "localhost"
port = "5432"
database = "amex_fraud_analytics"

connection_string = (f"postgresql+psycopg2://{username}:{password}"f"@{host}:{port}/{database}")
engine = create_engine(connection_string)

#  load actual csv
df= pd.read_csv(file_path)

df.rename(columns={"Time": "time_seconds", "Amount": "amount","Class": "classs"}, inplace= True)
print("Rows:", len(df))

print("\n------ dataset shape-------")
print(df.shape)

print('\n -- first 5 rows--')
print(df.head())

# column name
print(df.columns.to_list())

# data type
print(df.dtypes)

# missing value
print(df.isnull().sum().sum())

# Duplicate rows
print(df.duplicated().sum())



print("\n -- Amount Summary--")
print(df["amount"].describe())

df.to_sql(name="credit_card_staging",
          con=engine,
          schema="raw",
          if_exists="replace",
          index=False,
          chunksize=10000,
          method="multi"
          )
print("Upload Completed")