"""
Part D 

Prompt AI:
 "Explain EDA steps using Pandas with examples."

--- AI Output Documented Below ---

Exploratory Data Analysis (EDA) in Pandas involves several typical steps to understand your data:

1. Data Loading and Quick Peek
   - Using `pd.read_csv('file.csv')` to load data.
   - Using `df.head()` to look at the first few rows.
   - Using `df.tail()` to look at the last few rows.

2. Understanding Data Structure
   - `df.shape` gives the number of rows and columns.
   - `df.info()` shows column data types and non-null counts.

3. Data Cleaning (Handling Missing Values)
   - `df.isnull().sum()` finds missing values per column.
   - `df.dropna()` drops rows with missing values.
   - `df['col'].fillna(value)` fills missing values.

4. Summary Statistics
   - `df.describe()` displays basic math (mean, min, max, std) for numeric columns.

5. Categorical Data exploration
   - `df['category_column'].value_counts()` returns counts of unique values in a column.
   - `df['category_column'].unique()` returns all unique categories.

--- Evaluate Correctness ---
Evaluation:
The AI output is highly accurate, concise, and perfectly suited for a beginner.
It successfully lists the core EDA commands available in Pandas such as head(), info(),
isnull(), value_counts(), and describe(), mapped logically to the steps of the EDA process.
"""
