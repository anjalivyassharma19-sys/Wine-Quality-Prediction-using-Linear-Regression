#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd

df = pd.read_csv("wine data.csv")
print(df)

# Check missing values
print(df.isnull().sum())

# Remove missing values
data = df.dropna()
print(data)

# Independent variables
x = data[[
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol"
]]

print(x)

# Dependent variable
y = data["quality"]
print(y)

# Split dataset
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# Linear Regression
from sklearn.linear_model import LinearRegression

model = LinearRegression()
lr = model.fit(x_train, y_train)

# Prediction
prediction = lr.predict(x_test)
print(prediction)

# Calculate RMSE
import numpy as np
from sklearn.metrics import mean_squared_error

rmse = np.sqrt(mean_squared_error(y_test, prediction))
print("RMSE:", rmse)

# RMSE percentage
rmse_percent = (rmse / y_test.mean()) * 100
print("RMSE Percentage:", rmse_percent)


# In[ ]:




