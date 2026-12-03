# Wine-Quality-Prediction-using-Linear-Regression
A machine learning project that predicts wine quality using Linear Regression based on physicochemical properties such as acidity, alcohol, density, and sulphates. Built using Python, Pandas, NumPy, and Scikit-learn.
Project Overview

This project focuses on predicting wine quality using Linear Regression, a supervised machine learning algorithm. The model uses physicochemical properties of wine, such as acidity, alcohol, density, and sulphates, to predict its quality score.

The project uses Python and popular data science libraries to preprocess the dataset, train a linear regression model, and evaluate its prediction performance.

Dataset

The dataset is stored in wine data.csv and contains the following independent variables:

Fixed Acidity

Volatile Acidity

Citric Acid

Residual Sugar

Chlorides

Free Sulfur Dioxide

Total Sulfur Dioxide

Density

pH

Sulphates

Alcohol

Target Variable:

Quality – The quality score of the wine.

Technologies and Libraries Used

Python

Pandas – Data loading and manipulation

NumPy – Numerical calculations

Scikit-learn – Model training, dataset splitting, and evaluation

Project Workflow

1. Import Libraries

Import the required Python libraries for data handling and machine learning.

2. Load Dataset

Load the wine dataset using Pandas.

3. Data Preprocessing

Check for missing values.

Remove missing values using dropna().

Separate independent and dependent variables.

4. Feature Selection

Select 11 physicochemical properties as independent variables (X).

The wine quality score is selected as the dependent variable (y).

5. Train-Test Split

Split the dataset into:

80% Training Data

20% Testing Data

The random_state=42 parameter ensures reproducibility.

6. Model Training

Train a Linear Regression model using the training dataset.

7. Prediction

Use the trained model to predict wine quality scores for the test dataset.

8. Model Evaluation

Evaluate the model using Root Mean Squared Error (RMSE).

RMSE Formula:

RMSE = √(Mean Squared Error)

A lower RMSE indicates better prediction accuracy.

RMSE Percentage:

RMSE Percentage = (RMSE / Mean of Actual Test Quality) × 100

How to Run the Project

Clone or download this repository.

Install the required libraries:

pip install pandas numpy scikit-learn

Place wine data.csv in the project directory.

Run the Python script:

python wine_quality.py

Expected Output

The program displays:

Original dataset

Missing value information

Cleaned dataset

Independent variables

Dependent variable

Predicted wine quality values

RMSE value

RMSE percentage

Note: Actual prediction and evaluation values depend on the dataset.

Conclusion

This project demonstrates how Linear Regression can be applied to predict wine quality based on its physicochemical properties.

It provides practical experience in data preprocessing, feature selection, train-test splitting, model training, prediction, and performance evaluation using Python.

Author
Anjali Sharma

License

This project is intended for educational and learning purposes.
