"""
Part C — Interview Ready (20%)
"""
import pandas as pd

"""
Q1 — What are types of machine learning?
Answer: The three main types of Machine Learning are:
1. Supervised Learning: Models are trained on labeled data (input and known output). Example: Regression and Classification.
2. Unsupervised Learning: Models are trained on unlabeled data to find hidden patterns. Example: Clustering and Dimensionality Reduction.
3. Reinforcement Learning: An agent learns to make decisions by taking actions in an environment to maximize a reward.
"""


print("Q2 (Coding) — Write code to: Separate features and target from dataset")

print("Code execution:")
test_data = {
    'Height': [170, 160, 180, 175],
    'Weight': [70, 55, 80, 75],
    'Gender': ['Male', 'Female', 'Male', 'Male']
}
df_test = pd.DataFrame(test_data)
print("Original Dataset:")
print(df_test)


features_X = df_test[['Height', 'Weight']] 
target_y = df_test['Gender']               

print("\nFeatures separated (X):")
print(features_X)
print("\nTarget separated (y):")
print(target_y)
print("\n")


"""
Q3 
Answer:
- Regression is used when the target variable is continuous and numerical. (e.g., predicting age, stock price, weight).
- Classification is used when the target variable is discrete and categorical. (e.g., predicting win/loss, animal type, medical diagnosis).
"""
