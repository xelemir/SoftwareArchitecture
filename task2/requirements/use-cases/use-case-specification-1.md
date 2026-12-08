# Use case UC-04 "Enter meal preferences"
## Metadata
|||
|--|---|
|ID|UC-04|
|Name|Enter meal preferences
|Author|Georg Reißner
|Version|V1.0|

## Specification
|||
|--|---|
|Actor|User|
|Goal|(Create) Meal plan|
|Description|The user provides their meal preferences starting with rougher categories ("Noodles today?") and refining it.
|Relations to other use cases| Needs UC-03 "Start new meal planning", <br>Includes UC-04-1 "Find matching meals", <br>Includes UC-04-2 "Rank meals"

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01)
- User filters up to date (UC-02)

#### Postconditions
- The system has a list of viable meals/recipes that make up the meal plan to suggest

### Main scenario
1. The (re)starts the meal planning (UC-03)
2. The system selects and presents a few categorizing questions that have not been recently asked
3. The user answers the questions (yes/no) by swiping (left/right)
4. The system filters the available recipes by the users hard filters, the known already provided answers and finds commonalities/differences between (e.g. cooking time, used ingredients) (UC-04-1) and presents them as questsions
5. The user answers the refining questions (yes/no) by swiping (left/right)
6. The system further filters the recipe list and ranks the options (UC-04-2)
7. Once only a handfull of recipe options are left, the system presents these options to the user


### Alternative scenario
3a. On desktop: The user answers the questions (yes/no) by clicking the corresponding button

5a. On desktop: The user answers the questions (yes/no) by clicking the corresponding button

7a. If after about 10 questions too many recipes are left to present to the user, the system uses the determined ranking to only present the top ~10 recipes

### Exception scenario
6b. After answering the rough categorization and refining commonality/difference questions, no viable recipes are left