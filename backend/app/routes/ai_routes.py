from fastapi import APIRouter
from app.services.ai_service import generate_meal_plan

router = APIRouter()

@router.get('/meal-plan')
def meal_plan(goal: str, weight: int):
    result = generate_meal_plan(goal, weight)
    return {
        'meal_plan': result
    }