# Use case UC-02-1 "Set hard filter values"
## Metadata
|||
|--|---|
|ID|UC-02-1|
|Name|Set hard filter values
|Author|Georg Reißner
|Version|V1.0|

## Specification
|||
|--|---|
|Actor|User|
|Goal|(Create) Meal plan|
|Description|The user provides the system with criteria it must always respect when selecting meals and categorization questions
|Relations to other use cases| Included by UC-02 "Update user profile"

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01a) or currently registering (UC-01b)

#### Postconditions
- The filters stored in the user profile are updated and non-conflicting
- The filters are not too restrictive to not allow any recipes

### Main scenario
1. The system presents the user with a list of all possible preference filters
2. The user selects their animal-product preference (meat, vegetarian, vegan)
3. The user adds items to the list of excluded ingredients (i.e. allergens, taste preferences)
4. The user sets a maximum allowed cooking time
5. The user (de)selects items from a list of allowed cooking methods/devices (e.g. (no) microwaving, (no) steam cooking, ...)
6. The system saves the filters

### Alternative scenario
4a. The user has no cooking time limit and sets the maximum cooking time to infinite

### Exception scenario
4b. The cooking time is too short to allow many/any recipes to be viable

5b. No cooking method is allowed (all cooking methods deselected)