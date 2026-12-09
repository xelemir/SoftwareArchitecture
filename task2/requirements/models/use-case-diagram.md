# Use case diagram
```mermaid
usecase-beta
systemBoundary ms["MealSwipe"]@{ type: package }:::system
    authorize("Authorize")
    register("Register new account")
    login("Login")
    logout("Logout")
    deleteAccount("Delete account")

    userProfile("Update user profile")
    profileFilters("Set hard filters (dietary, cooking time, ...)")
    profileData("Set profile defaults")

    newPlan("Start new meal planning")

    mealPref("Enter meal preferences")
    findMeals("Find matching recipes")
    healthEval("Evaluate recipe health against targets")

    generatePlan("Generate meal plan")
    rankPlans("Rank meal plans")
    varyMeals("Ensure varying meal plan")

    viewList("View shopping list")

    viewStats("View past planning/stats")
  
end

register ..> : extend authorize
login ..> : extend authorize
logout ..> : extend authorize
register ..> : include userProfile

userProfile ..> : include profileFilters
userProfile ..> : include profileData

mealPref ..> : include findMeals
mealPref ..> : include healthEval

generatePlan ..> : include rankPlans
rankPlans ..> : include varyMeals

actor User("User")
actor rc("Recipe catalog")
actor llm("LLM evaluator")

User -- authorize
User -- deleteAccount
User -- userProfile
User -- newPlan
User -- mealPref
User -- generatePlan
User -- viewList
User -- viewStats

mealPref -- rc
generatePlan -- rc
healthEval -- "Optional" -- llm
```

## List of use cases (incl. IDs)
|ID|Use case|
|--|--------|
|UC-01|Authorize|
|UC-01a|Login|
|UC-01b|Register new account|
|UC-01c|Logout|
|UC-02|Update user profile|
|UC-02-1|Set hard filters (dietary, cooking time, ...)|
|UC-02-2|Set profile defaults|
|UC-03|Start new meal planning|
|UC-04|Enter meal preferences|
|UC-04-1|Find matching recipes|
|UC-04-2|Evaluate recipe health against targets|
|UC-05|Generate meal plan|
|UC-05-1|Rank meal plans|
|UC-05-2|Ensure varying meal plan|
|UC-06|View shopping list|
|UC-07|View past planning/stats|
|UC-08|Delete account|