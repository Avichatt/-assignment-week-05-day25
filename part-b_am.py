"""
Part B — Stretch Problem (30%)
"""
import pandas as pd


try:
    df = pd.read_csv('sample_dataset.csv')
except FileNotFoundError:
    print("Please run part-a_am.py first to generate 'sample_dataset.csv'")
    exit()

print("--- Filter dataset using multiple conditions ---")

it_high_salary = df[(df['Department'] == 'IT') & (df['Salary'] > 80000)]
print("First 5 IT employees with Salary > 80000:")
print(it_high_salary.head())

print("\n--- Create a new column based on existing data ---")

df['Monthly_Salary'] = df['Salary'] / 12
print("Dataset with new 'Monthly_Salary' column (first 3 rows):")
print(df[['ID', 'Salary', 'Monthly_Salary']].head(3))

print("\n--- Sort dataset by a numerical column ---")

df_sorted = df.sort_values(by='Salary', ascending=False)
print("Top 5 highest paid employees:")
print(df_sorted.head())

print("\n--- Group data and compute mean ---")

dept_groups = df.groupby('Department')[['Salary', 'Age']].mean()
print("Average Salary and Age per Department:")
print(dept_groups)
