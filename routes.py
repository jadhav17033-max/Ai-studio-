
from fastapi import APIRouter

router = APIRouter()

@router.post("/generate-script")
def generate_script(prompt: str):
    return {
        "title": "AI Documentary",
        "hook": "This changed India forever...",
        "prompt": prompt
    }
