import logging

from fastapi import FastAPI, Request, Response, status
from fastapi.responses import JSONResponse

from exceptions import AIServiceError
from gemini_client import MacrosEstimate, ask_gemini_count_calories
from schemas import MealEstimateRequest

logger = logging.getLogger(__name__)
app = FastAPI(title="Macros App")


@app.exception_handler(AIServiceError)
async def ai_service_error_handler(request: Request, exc: AIServiceError):
    logger.exception("AI service error on %s", request.url.path)
    return JSONResponse(
        status_code=status.HTTP_502_BAD_GATEWAY,
        content={"detail": str(exc)},
    )


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}


@app.get("/health")
def health_check(response: Response):
    response.status_code = status.HTTP_200_OK
    return {"status": "healthy"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.post("/meals/estimate")
def get_estimate_meal_calories(
    body: MealEstimateRequest, response: Response
) -> MacrosEstimate:
    return ask_gemini_count_calories(body.meal)
