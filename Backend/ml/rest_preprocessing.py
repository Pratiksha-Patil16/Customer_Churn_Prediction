
import pandas as pd

from preprocessing import clean_data

# Load dataset
df = pd.read_csv("../../data/churn_train.csv")

# Apply preprocessing
cleaned_df = clean_data(df)

# Display results
print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)

print("\nCleaned columns:")
print(cleaned_df.columns.tolist())

print("\nFirst 5 rows:")
print(cleaned_df.head())

print("\nMissing values:")
print(cleaned_df.isnull().sum())
