import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
data={"Ad_Budet":[1000,2000,3000,4000,5000,6000,7000,8000],
      "Sales":[150,300,450,600,750,900,1050,1200]}
df=pd.DataFrame(data)
X=df[["Ad_Budet"]]
y=df["Sales"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
print("Training data length (80%):",len(X_train))
print("Testing data length (20%):",len(X_test))
model=LinearRegression()
model.fit(X_train,y_train)
print("Mode successfully trained!")
predictions=model.predict(X_test)
print("The Model Guessed:",predictions)
print("The Actual Truth:",y_test.values)
error=mean_absolute_error(y_test,predictions)
print(f"Mean Absolute Error (MAE): {error}")
print("IF MAE is 0.0,the model is literally predicting the future perfectly!")
new_budget=pd.DataFrame({"Ad_Budet":[5500]})
new_prediction=model.predict(new_budget)
print("The Model Guessed for sales in 5500 budget:",new_prediction)


