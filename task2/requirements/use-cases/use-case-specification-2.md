# Use case UC-05 "Generate meal plan"
## Metadata
|||
|--|---|
|ID|UC-05|
|Name|Select actual meal(s) from plan
|Author|Georg Reißner
|Version|V1.1|

## Specification
|||
|--|---|
|Actor|User|
|Goal|G-01 Meal plan, G-02 Shopping list (T-02 Create a meal plan, T-04 Create a shopping list)|
|Description|From the recipes the user liked, the system generates a plan of the requested number of meals and the priced shopping list. The user can save the plan.
|Relations to other use cases| Needs UC-04 "Enter meal preferences"; Includes UC-05-1 "Rank meal plans"; Followed by UC-06 "View shopping list"
|Preconditions|The user has liked recipes in the current session (UC-04).
|Postconditions|The meal plan and its shopping list are shown. If the user saved the plan, it is in the plan history (UC-07).

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01)
- Existing meal plan/list of viable meals (UC-04)

#### Postconditions
- A list of upcoming meals is stored for the user
- The shopping list of the user is up to date with all ingredients for the upcoming meals

### Main scenario
1. The user requests a meal plan.
2. The system generates a plan of the requested number of distinct liked recipes, with the requested servings, that satisfies the dietary exclusions, the cooking-time maximum, and the budget. It chooses the best-ranked plan (UC-05-1).
3. The system shows the plan summary: recipes, servings, cooking times, calorie and protein totals per person, deviation from each active target, and the estimated total cost.
4. The system derives the shopping list from the plan and prices it (UC-06).
5. The user saves the plan to the plan history.

### Alternative scenario
3a. The user is unhappy with the plan and returns to UC-04 to like more recipes, or changes the planning inputs (UC-03).

5a. The user does not save the plan.

### Exception scenario
2b. No compliant plan is found. The system names the cause (for example fewer liked recipes than requested meals, or a budget below the cheapest plan) and offers further discovery or changing the inputs.

3b. A price is missing for an ingredient. The system shows a missing-price notice instead of a total and makes no budget claim.
