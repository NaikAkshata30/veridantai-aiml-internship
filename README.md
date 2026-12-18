# VeridantAI – AI/ML Internship

This repository contains my daily tasks, projects, and learning progress during my AI/ML internship at VeridantAI.

## Daily Tasks

### Day 1 – Iris Classification
- Explored the Iris dataset and performed EDA.
- Built a Logistic Regression model.
- Evaluated model accuracy.

### Day 2 – Titanic Data Analysis
- Cleaned missing values and encoded categorical features.
- Performed EDA and visualized survival patterns.
- Compared Logistic Regression and Decision Tree using 5-fold cross-validation.
- Selected Logistic Regression as the final model.

### Day 3 – Feature Engineering & Model Tuning
- Created three new features and built a preprocessing pipeline.
- Compared Logistic Regression, Decision Tree and Random Forest.
- Used GridSearchCV for hyperparameter tuning.
- Evaluated models using precision, recall, F1-score and ROC-AUC.
- Saved the final Random Forest pipeline using Joblib.
- Created a passenger survival prediction function.

## Day 3 – Model Results

| Model | CV Mean | CV Std | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.14% | 1.76% | 80.45% | 72.87% | 85.07% |
| Decision Tree | 77.78% | 2.38% | 77.09% | 67.20% | 80.23% |
| Random Forest | 81.59% | 2.75% | 81.56% | 74.02% | 82.37% |

**Final Model:** Random Forest.

## Repository Files
- `day01_iris.ipynb`
- `day02_titanic.ipynb`
- `day03_titanic_tuning.ipynb`
- `titanic_model.joblib`

## Tools & Technologies
Python | Pandas | NumPy | Matplotlib | Seaborn | Scikit-learn | Joblib | Jupyter Notebook | Git & GitHub