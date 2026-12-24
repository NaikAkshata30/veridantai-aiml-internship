
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import os

app = FastAPI(title="SMS Spam Classifier API")

# Load the trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "spam_classifier_model.pkl")
model = joblib.load(MODEL_PATH)


class MessageInput(BaseModel):
    message: str = Field(min_length=1)


@app.get("/")
def home():
    return {"message": "SMS Spam Classifier API is running"}


@app.post("/classify")
def classify_message(data: MessageInput):
    prediction = model.predict([data.message])[0]

    return {
        "message": data.message,
        "prediction": prediction
    }
