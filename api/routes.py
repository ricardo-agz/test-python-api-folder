from fastapi import APIRouter

router = APIRouter()

@router.get("/random-route")
def get_random_number():
    return {
        "message": "Hello, World! Random Route"
    }
