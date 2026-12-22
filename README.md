# VeridantAI – AI/ML Internship

This repository contains my daily tasks, projects, and learning progress during my AI/ML internship at VeridantAI.

## Daily Tasks

### Day 1 – Iris Classification
- Explored the Iris dataset and performed Exploratory Data Analysis (EDA).
- Built a Logistic Regression model.
- Evaluated model accuracy.

### Day 2 – Titanic Data Analysis
- Cleaned missing values and encoded categorical features.
- Performed EDA and visualized survival patterns.
- Compared Logistic Regression and Decision Tree using 5-fold cross-validation.
- Selected Logistic Regression as the final model based on cross-validation performance.

### Day 3 – Feature Engineering & Model Tuning
- Created three new features: `family_size`, `is_alone`, and `fare_per_person`.
- Built preprocessing pipelines using `ColumnTransformer`.
- Compared Logistic Regression, Decision Tree, and Random Forest.
- Used 5-fold Stratified Cross-Validation.
- Applied `GridSearchCV` for hyperparameter tuning.
- Evaluated models using Accuracy, Precision, Recall, F1-score, and ROC-AUC.
- Visualized the ROC curve and analyzed feature importance.
- Saved the final tuned Decision Tree pipeline using Joblib.
- Created a `predict_passenger()` function to predict survival probabilities.

### Day 4 – California Housing Regression Workflow
- Performed EDA on the California Housing dataset (20,640 districts and 8 input features) and identified important income and geographic correlations.
- Engineered three features: `rooms_per_household`, `bedrooms_ratio`, and `population_per_household`.
- Built preprocessing pipelines using `ColumnTransformer`, `SimpleImputer`, and `StandardScaler` to prevent data leakage.
- Compared Linear Regression, Ridge Regression, Random Forest Regressor, and HistGradientBoostingRegressor using 5-fold KFold Cross-Validation.
- Tuned HistGradientBoostingRegressor using `RandomizedSearchCV` (`n_iter=20`).
- Evaluated the final model using RMSE, MAE, and R², and analyzed actual vs. predicted values, residuals, and permutation feature importance.
- Saved the trained pipeline as `housing_model.joblib` and implemented a reusable `predict_price()` function.

## Day 3 – Model Results

| Model | CV Mean | CV Std | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 1.92% | 80.45% | 72.87% | 85.07% |
| Decision Tree (Tuned) | 82.31% | 1.51% | 77.09% | 67.20% | 80.23% |
| Random Forest (Tuned) | 82.17% | 2.93% | 81.56% | 74.02% | 82.37% |

**Final Model:** Tuned Decision Tree.

The tuned Decision Tree achieved the highest CV mean (82.31%) and lowest standard deviation (1.51%) among the tuned models. However, its 0.14 percentage-point advantage over Random Forest is small relative to fold-to-fold variation. Random Forest achieved higher test accuracy and F1-score.

## Day 4 – Model Results

| Model | CV RMSE Mean | CV RMSE Std | Test RMSE | Test MAE | Test R² |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Linear Regression | 0.6743 | 0.0156 | 0.6738 | 0.4874 | 0.6535 |
| Ridge Regression | 0.6743 | 0.0156 | 0.6738 | 0.4874 | 0.6535 |
| Random Forest | 0.5133 | 0.0112 | 0.5049 | 0.3290 | 0.8055 |
| HistGradientBoosting (Baseline) | 0.4706 | 0.0100 | 0.4621 | 0.3088 | 0.8371 |
| HistGradientBoosting (Tuned) | 0.4621 | 0.0093 | 0.4496 | 0.2983 | 0.8457 |

**Final Model:** Tuned HistGradientBoostingRegressor.

The tuned model achieved the lowest mean CV RMSE (0.4621), improving modestly over the baseline model (0.4706). It achieved a test R² of 0.8457, with an MAE of approximately $29,830.

## Best Day 4 Hyperparameters

- Learning Rate: 0.08
- Maximum Iterations: 250
- Maximum Leaf Nodes: 31
- Maximum Depth: None
- Minimum Samples per Leaf: 20
- L2 Regularization: 0.1

## Repository Files

- `day01_iris.ipynb`
- `day02_titanic.ipynb`
- `day03_titanic_tuning.ipynb`
- `day04_housing_regression.ipynb`
- `titanic_model.joblib`
- `housing_model.joblib`

## Tools & Technologies

Python | Pandas | NumPy | Matplotlib | Seaborn | Scikit-learn | Joblib | Jupyter Notebook | Git & GitHub