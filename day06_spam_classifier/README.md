# SMS Spam Classifier using TF-IDF and Machine Learning

## Project Overview

An end-to-end SMS Spam Classification system that uses Natural Language Processing (NLP) and Machine Learning to classify messages as **Spam** or **Ham (Legitimate)**.

Three machine learning algorithms are trained and compared using TF-IDF:

- Multinomial Naive Bayes
- Logistic Regression
- Linear Support Vector Machine (SVM)

The best-performing model is integrated into a FastAPI application for real-time SMS classification.

## Dataset

- **Dataset:** SMS Spam Collection
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- **Original records:** 5,572
- **Duplicate records removed:** 403
- **Final records:** 5,169
- **Ham messages:** 4,516
- **Spam messages:** 653

## Technologies Used

- Python 3.11
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- TF-IDF
- Joblib
- FastAPI
- Pytest

## Project Workflow

1. Load and explore the SMS Spam Collection dataset.
2. Analyze class distribution, duplicates, and message lengths.
3. Remove duplicate records.
4. Perform stratified train-test splitting.
5. Convert text into numerical features using TF-IDF.
6. Train three machine learning models.
7. Perform 5-fold stratified cross-validation.
8. Compare accuracy, precision, recall, and F1-score.
9. Analyze the confusion matrix and incorrect predictions.
10. Save the selected model using Joblib.
11. Develop a REST API using FastAPI.
12. Test API functionality using Pytest.

## Model Performance

### Test Set Results

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Naive Bayes | 95.26% | 100.00% | 62.60% | 77.00% |
| Logistic Regression | 96.42% | 96.08% | 74.81% | 84.12% |
| Linear SVM | 98.16% | 96.67% | 88.55% | 92.43% |

### Selected Model: Linear SVM

Linear SVM achieved the highest test accuracy, recall, and F1-score among the three models.

- **Test F1-score:** 92.43%
- **Cross-validation mean F1-score:** 93.16%
- **Test accuracy:** 98.16%

## API Development

The trained Linear SVM pipeline is deployed using FastAPI.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks API availability |
| POST | `/classify` | Classifies an SMS message as spam or ham |

### Example Request

```json
{
  "message": "Congratulations! You have won a free prize. Call now!"
}
```

### Example Response

```json
{
  "message": "Congratulations! You have won a free prize. Call now!",
  "prediction": "spam"
}
```

### Swagger UI

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## API Testing

Automated testing was performed using Pytest and FastAPI TestClient.

Five test cases were implemented:

1. Home endpoint test.
2. Spam message classification.
3. Ham message classification.
4. Empty message handling.
5. Missing message validation.

**Test Result: 5 passed**

### Screenshots

**1. Spam Message Prediction**

![Swagger spam prediction](screenshots/swagger-UI-spam.png)

**2. Ham Message Prediction**

![Swagger ham prediction](screenshots/swagger-UI-ham.png)

**3. Pytest Results**

![Pytest results](screenshots/pytest-result.png)

## How to Run the Project

### 1. Install dependencies

Activate your virtual environment and install the required packages.

### 2. Start the FastAPI server

Run this command from the project root:

```bash
uvicorn main:app --reload --app-dir day06_spam_classifier
```

### 3. Open Swagger UI

Visit:

`http://127.0.0.1:8000/docs`

### 4. Run automated tests

From the project root:

```bash
pytest day06_spam_classifier/test_main.py -v
```

## Project Structure

```text
day06_spam_classifier/
│
├── data/
│   └── SMSSpamCollection
│
├── screenshots/
│   ├── swagger-UI-spam.png
│   ├── swagger-UI-ham.png
│   └── pytest-result.png
│
├── day06_spam_analysis.ipynb
├── main.py
├── test_main.py
├── spam_classifier_model.pkl
└── README.md
```

## Conclusion

This project demonstrates a complete machine learning workflow, from text preprocessing and exploratory data analysis to model evaluation, API deployment, and automated testing.

Linear SVM was selected as the final model based on its strong performance in identifying spam messages.