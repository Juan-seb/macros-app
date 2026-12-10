from pydantic import BaseModel, Field


class MacrosEstimate(BaseModel):
    meal: str
    calories: int
    protein: int
    carbs: int
    fats: int


class MealEstimateRequest(BaseModel):
    meal: str = Field(min_length=1, max_length=500)
