# Use case diagram
```mermaid
usecase-beta
systemBoundary ms["MealSwipe"]@{ type: package }:::system
    authorize("Authorize")
    register("Register new account")
    login("Login")

    userProfile("Update user profile")
    profileFilters("Set hard filter values")
    profileData("Set user data")

    newPlan("Start new meal planning")

    mealPref("Enter meal preferences")
    findMeals("Find matching meals")
    rankMeals("Rank meals")
    healthEval("Evaluate recipe health against diet")
    varyMeals("Ensure varying meal plan")

    selectMeal("Select actual meal(s) to shop for")

    viewList("View shopping list")

    viewStats("View past planning/stats")
  
end

register ..> : extend authorize
login ..> : extend authorize
register ..> : include userProfile

userProfile ..> : include profileFilters
userProfile ..> : include profileData

mealPref ..> : include findMeals
mealPref ..> : include rankMeals
rankMeals ..> : include healthEval
rankMeals ..> : include varyMeals

actor User("User")
actor rc("Recipe catalog")
actor llm("LLM evaluator")
actor sm("Supermarket (API)")

User -- authorize
User -- userProfile
User -- newPlan
User -- mealPref
User -- selectMeal
User -- viewList
User -- viewStats

mealPref -- rc
viewList -- sm
healthEval -- "Optional" -- llm
```