"""
Part A — Concept Application (40%)
"""
import pandas as pd
import numpy as np


np.random.seed(42)
data = {
    'ID': range(1, 601),
    'Age': np.random.randint(18, 65, size=600),
    'Salary': np.random.randint(30000, 120000, size=600),
    'Department': np.random.choice(['IT', 'HR', 'Finance', 'Sales', 'Marketing'], size=600),
    'Performance_Rating': np.random.choice([1, 2, 3, 4, 5, np.nan], size=600) # Inject missing values
}
df_generated = pd.DataFrame(data)
df_generated.to_csv('sample_dataset.csv', index=False)
print("Created 'sample_dataset.csv' successfully.\n")


df = pd.read_csv('sample_dataset.csv')


print("--- Basic Exploration ---")

print("First 5 rows:")
print(df.head(5))

print("\nLast 5 rows:")
print(df.tail(5))


print(f"\nShape of dataset: {df.shape}")
print(f"Column names: {list(df.columns)}")


print("\n--- Data Cleaning ---")

print("Missing values in each column:")
print(df.isnull().sum())


median_rating = df['Performance_Rating'].median()
df['Performance_Rating'] = df['Performance_Rating'].fillna(median_rating)
print("\nMissing values after filling:")
print(df.isnull().sum())


print("\n--- Descriptive Statistics ---")

desc_stats = df.describe()
print(desc_stats)


print("\nInterpretation of Salary:")
print(f"- Mean: On average, employees earn ${desc_stats['Salary']['mean']:.2f}")
print(f"- Min: The lowest salary is ${desc_stats['Salary']['min']:.2f}")
print(f"- Max: The highest salary is ${desc_stats['Salary']['max']:.2f}")
print(f"- Std: The variation or spread of salaries is ${desc_stats['Salary']['std']:.2f}")


print("\n--- Categorical Analysis ---")

print(f"Unique Departments: {df['Department'].unique()}")


print("\nFrequency count of Departments:")
print(df['Department'].value_counts())
