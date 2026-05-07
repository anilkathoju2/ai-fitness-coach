from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_meal_plan(goal, weight):
    prompt = f"""
    Create a healthy meal plan.

    Goal: {goal}
    Weight: {weight}

    Include:
    - breakfast
    - lunch
    - dinner
    - snacks
    - total calories
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content