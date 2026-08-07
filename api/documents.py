from fastapi import APIRouter

from services.api import get_openai_response

router = APIRouter()


@router.post("/summarise")
def create_summary(text: str):
    return get_openai_response(f'Give me a summary of the following text: {text}')