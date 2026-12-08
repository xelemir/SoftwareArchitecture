# Use case UC-05 "Select actual meal(s) to shop for"
## Metadata
|||
|--|---|
|ID|UC-05|
|Name|Select actual meal(s) from plan
|Author|Georg Reißner
|Version|V1.0|

## Specification
|||
|--|---|
|Actor|User|
|Goal|(Create) Shopping list|
|Description|From a list of viable recipes, the user selects the ones to cook, for which the system then creates a shopping list
|Relations to other use cases| Needs UC-04 "Enter meal preferences"

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01)
- Existing meal plan/list of viable meals (UC-04)

#### Postconditions
- A list of upcoming meals is stored for the user
- The shopping list of the user is up to date with all ingredients for the upcoming meals

### Main scenario
1. The system presents the user a selectable list of viable meals based on the entered meal preferences (UC-04)
2. The system annotates all meals with the approximate cooking time and cost for ingredients for the number of portions specified in the user profile
3. The user selects as many meals as they intend to shop for
4. The system aggregates the required ingredients into the shopping list


### Alternative scenario
2a. If the user has some or all ingredients for a recipe in stock, the system respects this in its price calculation and additionally annotates the recipe with the number of ingredients in stock

3a. The user is unhappy with the presented choices and returns to meal preference input (UC-04)

### Exception scenario
2b. If no price data is available for some ingredients, the system annotates the price as not including all ingredients/estimate