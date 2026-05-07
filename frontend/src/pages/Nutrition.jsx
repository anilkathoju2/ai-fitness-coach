import { useState } from 'react'
import API from '../services/api'

function Nutrition() {
  const [mealPlan, setMealPlan] = useState('')

  const generateMealPlan = async () => {
    const response = await API.get(
      '/meal-plan?goal=weight-loss&weight=80'
    )

    setMealPlan(response.data.meal_plan)
  }

  return (
    <div>
      <button onClick={generateMealPlan}>
        Generate AI Meal Plan
      </button>

      <pre>{mealPlan}</pre>
    </div>
  )
}

export default Nutrition