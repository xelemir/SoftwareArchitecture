# Use case UC-04 "Enter meal preferences"
## Metadata
|||
|--|---|
|ID|UC-04|
|Name|Enter meal preferences
|Author|Georg Reißner
|Version|V1.1|

## Specification
|||
|--|---|
|Actor|User|
|Goal|G-01 Meal plan (T-01 Enter preferences, T-03 Select meals)|
|Description|The user narrows the recipes with coarse yes/no questions ("Noodles today?") and then likes or dislikes dish cards. The liked recipes are the input for the meal plan.
|Relations to other use cases| Needs UC-03 "Start new meal planning"; Includes UC-04-1 "Find matching recipes"; Includes UC-04-2 "Evaluate recipe health against targets"; Followed by UC-05 "Generate meal plan"
|Preconditions|The user is signed in and has entered the planning inputs (UC-03).
|Postconditions|The session contains the user's question answers and recipe likes and dislikes.

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01)
- User filters up to date (UC-02)

#### Postconditions
- The system has a list of viable meals/recipes that make up the meal plan to suggest

### Main scenario
1. The user starts a new meal planning (UC-03).
2. The system excludes all recipes that violate the dietary exclusions or the cooking-time maximum (UC-04-1).
3. The system asks a coarse yes/no question about a preference attribute that can change the remaining recipes.
4. The user answers the question by swiping right (yes) or left (no), or with the yes/no buttons.
5. The system narrows the remaining recipes (UC-04-1). Steps 3 to 5 repeat until no question can change the remaining recipes.
6. The system shows a dish card with name, cooking time, calories and protein, estimated cost, allergens, and health evaluation (UC-04-2).
7. The user likes the recipe by swiping right or dislikes it by swiping left, or uses the like/dislike buttons.
8. Steps 6 and 7 repeat until the user requests a meal plan (UC-05).

### Alternative scenario
4a. The user revises an earlier answer. The system recomputes the remaining recipes and continues with step 3.

5a. The user switches to dish cards before all questions are answered. The system continues with step 6.

6a. The user opens the recipe details. The system shows the ingredients with quantities and the instructions.

### Exception scenario
5b. / 6b. No recipe or no undecided recipe remains. The system says so and offers to revise answers, change the planning inputs or dietary exclusions, or start a new session. It does not relax the dietary exclusions, the cooking-time maximum, or the budget.
