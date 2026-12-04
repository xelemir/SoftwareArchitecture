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
selectMeal -- sm
viewList -- sm
healthEval -- "Optional" -- llm
```

## List of use cases (incl. IDs)
|ID|Use case|
|--|--------|
|UC-01|Authorize|
|UC-01a|Login|
|UC-01b|Register new account|
|UC-02|Update user profile|
|UC-02-1|Set hard filter values|
|UC-02-2|Set user data|
|UC-03|Start new meal planning|
|UC-04|Enter meal preferences|
|UC-04-1|Find matching meals|
|UC-04-2|Rank meals|
|UC-04-3|Evaluate recipe health against diet|
|UC-04-4|Ensure varying meal plan|
|UC-05|Select actual meal(s) to shop for|
|UC-06|View shopping list|
|UC-07|View past planning/stats|