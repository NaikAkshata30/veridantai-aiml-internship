from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field, model_validator


# Load the trained pipeline once when the API starts.
MODEL_PATH = Path(__file__).resolve().parents[2] / "housing_model.joblib"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load(MODEL_PATH)
    yield
    app.state.model = None


app = FastAPI(
    title="California Housing Price Prediction API",
    description="Predicts median house values for California districts.",
    version="1.0.0",
    lifespan=lifespan
)


class DistrictFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")

    MedInc: float = Field(gt=0, le=20, description="Median income")
    HouseAge: float = Field(ge=1, le=52)
    AveRooms: float = Field(gt=0, le=200)
    AveBedrms: float = Field(gt=0, le=50)
    Population: float = Field(ge=0, le=40000)
    AveOccup: float = Field(gt=0, le=1500)
    Latitude: float = Field(ge=32, le=42)
    Longitude: float = Field(ge=-125, le=-114)

    @model_validator(mode="after")
    def validate_bedrooms(self):
        if self.AveBedrms > self.AveRooms:
            raise ValueError("Average bedrooms cannot exceed average rooms.")
        return self


@app.get("/health")
def health(request: Request):
    return {
        "status": "ok",
        "model_loaded": getattr(request.app.state, "model", None) is not None
    }


@app.post("/predict")
def predict(features: DistrictFeatures, request: Request):
    model = getattr(request.app.state, "model", None)

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Prediction model is not loaded."
        )

    input_df = pd.DataFrame([features.model_dump()])

    # Recreate the engineered features used during Day 4 training.
    input_df["rooms_per_household"] = (
        input_df["AveRooms"] / input_df["AveOccup"]
    )
    input_df["bedrooms_ratio"] = (
        input_df["AveBedrms"] / input_df["AveRooms"]
    )
    input_df["population_per_household"] = (
        input_df["Population"] / input_df["AveOccup"]
    )

    predicted_value = float(model.predict(input_df)[0])

    return {
        "predicted_price": round(predicted_value * 100000, 2),
        "currency": "USD"
    }
