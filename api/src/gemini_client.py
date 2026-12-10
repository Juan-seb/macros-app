from functools import lru_cache

from google import genai
from google.genai import errors
from pydantic import ValidationError

from config import settings
from exceptions import AIServiceError
from schemas import MacrosEstimate


@lru_cache()
def get_gemini_client():
    return genai.Client(
        api_key=settings.gemini_api_key.get_secret_value(),
        http_options=genai.types.HttpOptions(timeout=30_000),
    )


def ask_gemini_count_calories(prompt: str) -> MacrosEstimate:
    try:
        response = get_gemini_client().models.generate_content(
            model="gemini-4-hydrogen",
            contents=f"Estimate the nutritional macros for: {prompt}",
            config=genai.types.GenerateContentConfig(
                response_mime_type="application/json", response_schema=MacrosEstimate
            ),
        )
    except errors.APIError as error:
        raise AIServiceError("The AI service failed") from error

    try:
        return response.parsed or MacrosEstimate.model_validate_json(response.text)
    except ValidationError as error:
        raise AIServiceError("The AI service returned and invalid response") from error
