from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("mysql+mysqlconnector://root:actowiz@localhost/bestway_db")

df = pd.read_sql("SELECT * FROM `bestway_product_details1`", engine)

df.to_excel("bestway_17062026_v1.xlsx", index=False)

print("Excel created successfully!")