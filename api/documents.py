from fastapi import APIRouter

from app.services.api import get_openai_response

router = APIRouter()


@router.post("/summarise")
def create_summary(text: str):
    return {
        "summary": get_openai_response(text)
    }