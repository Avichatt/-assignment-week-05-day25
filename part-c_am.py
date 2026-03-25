"""
Part C 
"""
import pandas as pd

"""
Q1 — What is EDA? Why is it important?
Answer: EDA stands for Exploratory Data Analysis. It is the process of examining and summarizing
datasets to understand their main characteristics, often using visual methods. It is important
because it helps to discover patterns, spot anomalies, test hypotheses, and check assumptions
before applying machine learning models or statistical techniques.
"""

print("Q2 (Coding) — Filter rows where a column value is greater than average")
try:
    
    df = pd.read_csv('sample_dataset.csv')
    
    avg_salary = df['Salary'].mean()
    print(f"The average salary is: {avg_salary:.2f}")
    
   
    above_avg_df = df[df['Salary'] > avg_salary]
    
    print("\nEmployees with salary greater than average (first 5):")
    print(above_avg_df.head())
except Exception as e:
    print(f"Note: Please run part-a_am.py first to generate the dataset. Error: {e}")

"""
Q3 — What insights can we get from describe()?
Answer: The describe() function in Pandas provides descriptive statistics for numerical columns.
Insights we can get include:
- Count: To see how many non-null records exist (helps spot missing values).
- Mean & Median (50%): To see the central tendency of the data. If mean > median, it might be right-skewed.
- Min & Max: To find the range of values and identify potential extreme outliers.
- Std (Standard Deviation): To see how spread out the data points are from the mean.
- Quartiles (25%, 50%, 75%): To understand the distribution and interquartile range.
"""
