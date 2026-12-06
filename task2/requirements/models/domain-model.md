# Domain Model – MealSwipe

## UML Conceptual Class Diagram

```mermaid
classDiagram
    class UserAccount {
        email : String
        passwordHash : String
    }

    class AuthenticatedSession

    class UserProfile {
        dietType : String
        excludedAllergens : List~String~
        defaultCalorieTargetKcal : decimal [0..1]
        defaultProteinTargetG : decimal [0..1]
        defaultCookingTimeMaximumMinutes : int [0..1]
    }

    class SwipeSession

    class CoarseQuestion {
        preferenceAttribute : String
    }

    class QuestionAnswer {
        yes : boolean
    }

    class Swipe {
        liked : boolean
    }

    class Recipe {
        id : String
        name : String
        instructions : String
        originalServings : int
        cookingTimeMinutes : int
        kcal : decimal
        proteinG : decimal
        preferenceTags : List~String~
        dietaryTags : List~String~
        allergens : List~String~
        attribution : String
    }

    class RecipeProvider {
        name : String
    }

    class RecipeItem {
        quantity : Quantity
    }

    class Ingredient {
        name : String
    }

    class Retailer {
        name : String
    }

    class IngredientPrice {
        unitPriceEur : UnitPrice
    }

    class HealthEvaluation {
        calorieClassification : String [0..1]
        proteinClassification : String [0..1]
        explanation : String
        source : String
    }

    class PlanningInputs {
        mealCount : int
        servings : int
        budgetEur : decimal [0..1]
        cookingTimeMaximumMinutes : int [0..1]
        calorieTargetKcal : decimal [0..1]
        proteinTargetG : decimal [0..1]
    }

    class MealPlan

    class SavedPlan {
        savedOn : Date
    }

    class GamificationProgress {
        enabled : boolean
        planningStreakWeeks : int
        distinctRecipeCount : int
        plansMeetingTargetsCount : int
    }

    class ShoppingList

    class PriceSnapshot

    class ShoppingListItem {
        quantity : Quantity
        unitPriceEur : UnitPrice [0..1]
    }

    UserAccount "1" *-- "1" UserProfile : owns
    UserAccount "1" *-- "0..*" AuthenticatedSession : establishes
    UserAccount "1" *-- "0..*" SavedPlan : owns plan history
    UserAccount "1" *-- "0..1" GamificationProgress : tracks
    UserProfile "0..*" --> "0..*" Ingredient : excludes

    UserProfile "1" *-- "0..*" SwipeSession : owns
    SwipeSession "1" *-- "1" PlanningInputs : uses
    SwipeSession "1" *-- "0..*" CoarseQuestion : asks
    CoarseQuestion "1" *-- "0..1" QuestionAnswer : records
    SwipeSession "0..*" --> "0..*" Recipe : candidate pool
    SwipeSession "1" *-- "0..*" Swipe : contains
    Swipe "0..*" --> "1" Recipe : refers to

    Recipe "0..*" --> "0..1" RecipeProvider : sourced from
    Recipe "1" *-- "1..*" RecipeItem : contains
    RecipeItem "0..*" --> "1" Ingredient : specifies

    Retailer "0..1" -- "0..*" IngredientPrice : provides
    IngredientPrice "0..*" --> "1" Ingredient : prices

    SwipeSession "1" -- "0..*" HealthEvaluation : presents
    HealthEvaluation "0..*" --> "1" Recipe : evaluates

    SwipeSession "1" --> "0..*" MealPlan : produces
    MealPlan "1" *-- "1" PlanningInputs : retains a copy
    MealPlan "0..*" o-- "1..14" Recipe : includes
    MealPlan <|-- SavedPlan
    GamificationProgress ..> SavedPlan : derived from
    MealPlan "1" *-- "1" ShoppingList : has
    ShoppingList "1" *-- "1" PriceSnapshot : uses
    PriceSnapshot ..> IngredientPrice : captures catalog prices
    ShoppingList "1" *-- "1..*" ShoppingListItem : contains
    ShoppingListItem "0..*" --> "1" Ingredient : lists
```

## Domain Glossary

| Domain Concept | Definition |
|---|---|
| `UserAccount` | A registered account with a unique e-mail address and a password credential. It owns the user's profile, plan history, and optional gamification progress. |
| `AuthenticatedSession` | A sign-in session that grants access to the user's account data while it is valid. |
| `UserProfile` | The user's diet type, excluded allergens and catalog ingredients, and optional defaults for nutrition targets and the cooking-time maximum. |
| `SwipeSession` | A recipe discovery session with current planning inputs, a candidate pool, question answers, and swipes. |
| `CoarseQuestion` | A yes/no question about a preference attribute of the candidate recipes. |
| `QuestionAnswer` | The user's current answer to a coarse question. |
| `Swipe` | A like or dislike for a recipe in a swipe session. |
| `Recipe` | A catalog entry with ingredients, preparation instructions, nutrition, optional preference tags, and source and licence attribution. A dish card presents a recipe during discovery. |
| `RecipeProvider` | A source that supplies recipe content, such as a recipe platform. |
| `RecipeItem` | The quantity of an ingredient specified in a particular recipe. |
| `Ingredient` | A food item that can be referenced by recipes, prices, and shopping lists. |
| `Retailer` | A grocery seller associated with ingredient prices. |
| `IngredientPrice` | A catalog price in EUR per stated unit of an ingredient, optionally attributed to a retailer. |
| `HealthEvaluation` | A comparison of a recipe's calories and protein with the active targets, with an explanation and a label identifying the evaluation source. |
| `PlanningInputs` | The requested meal count and servings, optional EUR budget and cooking-time maximum, and optional calorie and protein targets per person for the whole plan. The profile nutrition defaults apply per meal. |
| `MealPlan` | A system-generated selection of distinct liked, eligible recipes. Each recipe fills one meal slot. |
| `SavedPlan` | A meal plan kept in the user's history with its original recipes, settings, nutrition, shopping list, and price snapshot. |
| `GamificationProgress` | Optional progress computed from saved plans. It tracks consecutive calendar weeks with a saved plan, distinct recipes in saved plans, and the number of saved plans that met all active targets within 10%. |
| `ShoppingList` | The combined ingredient requirements for a meal plan. Its estimated total cost is calculated from the list items. |
| `PriceSnapshot` | The catalog unit-price values used for one shopping-list calculation and retained with a saved plan. |
| `ShoppingListItem` | A combined quantity for an ingredient, with the unit price used for the estimate when available. |
| `Quantity` | An amount with its measurement unit, such as 250 g, 200 ml, or 2 pieces. |
| `UnitPrice` | An amount in EUR per stated unit, such as EUR 2 per kg. |

## Domain Constraints

- An authenticated user can access only their own profile, sessions, saved plans, history, shopping lists, and progress. Confirmed account deletion removes the user's account data and invalidates their sessions. A session becomes invalid at sign-out or after at most 30 minutes of inactivity.
- Dietary exclusions reflect one diet type (no restriction, vegetarian, or vegan), any of the 14 supported allergen groups, and individually excluded catalog ingredients. Recipes must meet these exclusions and the active cooking-time maximum to remain candidates. Missing or contradictory metadata for an active exclusion makes a recipe ineligible.
- Planning inputs can override the profile cooking-time default. A default nutrition target for the whole plan is the corresponding profile per-meal target multiplied by the number of meals.
- A yes answer retains candidates with the queried preference tag. A no answer removes them. The user can revise an answer. Changed answers or settings update the candidate pool and affected health evaluations before the next recommendation or plan.
- A meal plan includes exactly the requested number of distinct eligible recipes liked in the same swipe session. An active budget requires complete pricing and a plan within that budget. Compliant plans are ranked by nutrient fit, cost, variety, and cooking time, in that order, with the recipe-ID tie-break defined in FR-16.
- A health evaluation shows the actual nutrition and active comparison targets. It classifies each active target as below, within, or above target, with a 10% tolerance. Its source is `rule-based`, `AI-generated`, or `rule-based (AI unavailable)`. The optional LLM can supply an explanation while the rule-based classifications remain in effect.
- The shopping list combines quantities of the same ingredient in matching or compatible units. All lines use the same catalog price snapshot. Line costs are rounded half-up to cents and summed for the estimate and budget check. A missing price is shown as a notice. A complete total and budget check require a price for every line.
- Saved plans retain their original settings, recipes, nutrition, shopping lists, and price snapshots. Plan ranking uses saved recipes for variety. Gamification can be turned off independently of planning.
