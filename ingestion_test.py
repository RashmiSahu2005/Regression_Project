

from src.components.data_collection import DataIngestion

ingestion = DataIngestion()

train_df, test_df = ingestion.initiate_data_ingestion()

print("Train Shape:", train_df.shape)
print("Test Shape:", test_df.shape)

"""import pandas as pd

df = pd.read_csv("notebook/data/indian_tech_jobs_2026.csv")

print(df.columns.tolist())"""