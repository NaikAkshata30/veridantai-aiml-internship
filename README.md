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

## Day 3 – Model Results

| Model | CV Mean | CV Std | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 1.92% | 80.45% | 72.87% | 85.07% |
| Decision Tree (Tuned) | 82.31% | 1.51% | 77.09% | 67.20% | 80.23% |
| Random Forest (Tuned) | 82.17% | 2.93% | 81.56% | 74.02% | 82.37% |

**Final Model:** Tuned Decision Tree.

The tuned Decision Tree was selected because it achieved the highest cross-validation mean (82.31%) and the lowest standard deviation (1.51%) among the tuned models. Random Forest achieved higher test accuracy and F1-score.

## Repository Files

- `day01_iris.ipynb`
- `day02_titanic.ipynb`
- `day03_titanic_tuning.ipynb`
- `titanic_model.joblib`

## Tools & Technologies

Python | Pandas | NumPy | Matplotlib | Seaborn | Scikit-learn | Joblib | Jupyter Notebook | Git & GitHub