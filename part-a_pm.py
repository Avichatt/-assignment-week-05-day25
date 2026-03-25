"""
Part A 

--- Problem Identification ---
Classify the following problems:

1. A system predicts whether an email is spam or not using past labeled emails.
Classification: Supervised Learning (Classification)

2. A retail company groups customers based on purchasing behavior without any predefined labels.
Classification: Unsupervised Learning (Clustering)

3. A robot learns to walk by trying different movements and receiving rewards when it moves correctly.
Classification: Reinforcement Learning

4. A model predicts house prices based on features like area, location, and number of rooms.
Classification: Supervised Learning (Regression)

5. An e-commerce platform recommends similar products based on user browsing history.
Classification: Unsupervised Learning / Recommendation Systems


--- Regression vs Classification ---
Identify type based on target variable and justify.
If target is continuous/numerical (e.g., Temperature, Price): It is a Regression task.
Justification: Regression predicts a quantity.
If target is categorical/discrete (e.g., Yes/No, Red/Blue, Spam/Not Spam): It is a Classification task.
Justification: Classification assigns data to specific categories/classes.
"""

import pandas as pd

print("--- Dataset Understanding ---")

data = {
    'Area_sqft': [1200, 1500, 800, 2000, 1100],  
    'Bedrooms': [3, 4, 2, 4, 3],                 
    'Age_years': [10, 5, 20, 2, 15],             
    'Price_USD': [250000, 400000, 150000, 500000, 220000]
}

df = pd.DataFrame(data)
print("Small Supervised Machine Learning DataFrame (House Prices):")
print(df)

print("\n--- Separate features (X) and target (y) ---")


X = df[['Area_sqft', 'Bedrooms', 'Age_years']] 
y = df['Price_USD']                            

print("\nFeatures (X):")
print(X)

print("\nTarget (y):")
print(y)
