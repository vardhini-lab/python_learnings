import re
# text="Hello,my name is vardhini and my email is vbt@gmail.com"
# pattern=r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
# match=re.search(pattern,text)
# if match:
#     print("Email found:",match.group())
# else:
#     print("email not found.")
# text1="there are 26 students in class 10A and 25 students in class 10B"
# pattern="[0-9]+"
# matches=re.findall(pattern,text1)
# print("Numbers found:",matches)
# date_string= "2026-05-16"
# date_pattern=r"\d{4}-\d{2}-\d{2}"
# if re.match(date_pattern,date_string):
#     print("Valid Date")
# else:
    # print("Invalid Date")
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data={"Hours_Studied":[2,3,5,7,9],"Test_Score":[55,60,75,85,95],"Hours_Playing_Games":[5,4,2,1,0]}
# df=pd.DataFrame(data)
# print(df)
# corr_matrix=df.corr()
# print(corr_matrix)
# plt.figure(figsize=(6,4))
# sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
# plt.title("Correlation Matrix Heatmap")
# plt.show()
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)

# Generate some synthetic business data
ad_spend = np.random.uniform(1000, 10000, 200)
store_traffic = ad_spend * np.random.uniform(0.5, 1.5, 200) + np.random.normal(0, 500, 200)
sales = (ad_spend * 2.5) + (store_traffic * 1.2) + np.random.normal(5000, 2000, 200)
competitor_price = np.random.uniform(10, 50, 200) 

# Combine into a single dataset
df = pd.DataFrame({
    'Ad_Spend': ad_spend,
    'Store_Traffic': store_traffic,
    'Competitor_Price': competitor_price,
    'Total_Sales': sales
})
corr_matrix = df.corr()
print(corr_matrix)

# 2. Setup Machine Learning Variables
X = df[['Ad_Spend', 'Store_Traffic']] # Features (inputs)
y = df['Total_Sales']                 # Target (output)

# Visualize the relationship between Ad_Spend and Total_Sales
plt.scatter(df['Ad_Spend'],df['Total_Sales'])
plt.xlabel("Ad Spend")
plt.ylabel("Total Sales")
plt.title("Ad Spend vs Total Sales")
plt.show()

# Visualize the relationship between Store_Traffic and Total_Sales
plt.scatter(df['Store_Traffic'],df['Total_Sales'])
plt.xlabel("Store Traffic")
plt.ylabel("Total Sales")
plt.title("Store Traffic vs Total Sales")
plt.show()

# 3. Hide 20% of the data for testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train the Model (Find the line of best fit)
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Predict on hidden test data
predictions = model.predict(X_test)

# 6. Evaluate accuracy
print("\n--- Model Evaluation ---")
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"R-squared (R2): {r2:.2f}")

# 7. Analyze the math behind the predictions
print("\n--- Model Coefficients ---")
print(f"Intercept (Base Sales): {model.intercept_:.2f}")
print(f"Ad Spend Multiplier: {model.coef_[0]:.2f}")
print(f"Store Traffic Multiplier: {model.coef_[1]:.2f}")