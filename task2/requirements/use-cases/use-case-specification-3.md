# Use case UC-02-1 "Set dietary exclusions"
## Metadata
|||
|--|---|
|ID|UC-02-1|
|Name|Set dietary exclusions
|Author|Georg Reißner
|Version|V1.1|

## Specification
|||
|--|---|
|Actor|User|
|Goal|QG-04 Respect dietary restrictions (T-01 Enter preferences)|
|Description|The user sets the dietary exclusions that the system must always respect when it selects questions, dish cards, and meal plans.
|Relations to other use cases| Included by UC-02 "Update user profile"
|Preconditions|The user is signed in.
|Postconditions|The dietary exclusions are saved and apply to all later questions, dish cards, and plans.

## Scenarios
### Conditions
#### Preconditions
- User logged in (UC-01a) or currently registering (UC-01b)

#### Postconditions
- The filters stored in the user profile are updated and non-conflicting
- The filters are not too restrictive to not allow any recipes

### Main scenario
1. The system shows the current dietary exclusions.
2. The user selects the diet type (no restriction, vegetarian, vegan).
3. The user selects the allergen groups to exclude from the 14 groups of EU Regulation 1169/2011.
4. The user adds catalog ingredients to exclude (for example for taste reasons).
5. The system saves the dietary exclusions and recomputes the remaining recipes of an open session.

### Alternative scenario
4a. The user removes an ingredient from the exclusion list.

### Exception scenario
5b. The dietary exclusions leave no eligible recipe. The system saves them and informs the user during discovery (UC-04, exception 5b).
