# Behavioral View

This view shows how the MealSwipe components interact at runtime to realize the use cases specified in detail in Sheet 2 ([use-cases](../../task2/requirements/use-cases/)).

| Diagram            | Use case | Content                                           |
| ------------------ | -------- | ------------------------------------------------- |
| Sequence Diagram 1 | UC-04    | Start discovery and coarse questions              |
| Sequence Diagram 2 | UC-04    | Dish cards with health evaluation                 |
| Sequence Diagram 3 | UC-04    | Failure: the LLM provider does not respond        |
| Sequence Diagram 4 | UC-05    | Generate, show and save a meal plan               |
| Sequence Diagram 5 | UC-02-1  | Set dietary exclusions and update an open session |

Interactions that are already shown are referenced and not drawn again (authentication and ownership check, hard filter, empty pool during discovery, LLM fallback).

MealSwipe is a **modular monolith with ports and adapters** (NFR-09, NFR-10). All participants inside the box *MealSwipe backend* are modules or adapters of **one process and one deployment unit** (NFR-15). Calls between them are local method calls, not network calls. Only the Web Client, the External LLM Provider and the database are outside this process.

## Conventions

- `->>` synchronous call, `-->>` return, `-)` asynchronous message, `--)` asynchronous return or event.
- A return at the start of a loop iteration answers the request of the previous iteration (or the start request).
- The Session Repository is the persistence adapter of the Discovery Module, the Plan Repository that of the Meal Planning Module. Each of their calls is a database transaction in the same request. The database is not drawn. Repository calls inside the Profile and Recipe Catalog modules are internal and not shown.
- Every request from the Web Client carries the session token. The REST API authenticates it (FR-01.2, NFR-17) and passes the `userId` on. The module that owns the resource rejects the request if the swipe session, plan or profile does not belong to this user (FR-01.4, NFR-07). This check is drawn once in Sequence Diagram 1.
- Domain events (for example `DietaryExclusionsChanged`) are published on an in-process event bus. The publisher does not depend on the subscriber. Handlers run before the request returns.

## Interfaces used in this view

The structural view must provide these components and interfaces (Sheet 3, "Revise when").

| Interface | Provided by | Operations used here |
|---|---|---|
| REST API (HTTPS, JSON, server-sent events) | REST API (driving adapter) | Discovery: `POST /sessions`, `POST /sessions/{id}/answers`, `PUT /sessions/{id}/answers/{questionId}`, `POST /sessions/{id}/dish-cards`, `POST /sessions/{id}/swipes`, `PUT /sessions/{id}/planning-inputs`, event stream `GET /sessions/{id}/events`. Catalog: `GET /recipes/{id}`, `GET /ingredients?query=`. Planning: `POST /sessions/{id}/meal-plan`, `POST /meal-plans/{planId}/save`. Profile: `GET /profile/dietary-exclusions`, `PUT /profile/dietary-exclusions` |
| `DiscoveryUseCases` | Discovery Module | `startSession`, `answerQuestion`, `reviseAnswer`, `switchToDishCards`, `recordSwipe`, `updatePlanningInputs` |
| `DiscoveryQuery` | Discovery Module | `getPlanningContext(userId, sessionId)` |
| `DietaryExclusionsChanged` (event subscriber) | Discovery Module | `onDietaryExclusionsChanged(userId, exclusions)` |
| `ProfileQuery` | Profile Module | `getProfile(userId)`, `getDietaryExclusions(userId)` |
| `ProfileCommands` | Profile Module | `updateDietaryExclusions(userId, exclusions)`, publishes `DietaryExclusionsChanged` |
| `RecipeCatalog` | Recipe Catalog Module | `findEligibleRecipes(exclusions, cookingTimeMax)`, `getRecipeDetails(recipeId)`, `searchIngredients(query)`, `getPriceSnapshot(ingredientIds)` |
| `HealthEvaluation` | Health Evaluation Module | `evaluate(recipeId, nutrients, perMealTargets)`, event `evaluationUpdated`, `evaluatePlan(planTotals, planTargets)` |
| `HealthEvaluator` (port, FR-12) | Rule-based evaluator (inside the Health Evaluation Module), LLM Evaluator Adapter | `evaluate(nutrients, targets)` |
| `MealPlanning` | Meal Planning Module | `generatePlan(userId, sessionId)`, `savePlan(userId, planId)` |
| `ShoppingList` | Shopping List Module | `estimateCost(recipes, servings, snapshot)`, `createShoppingList(recipes, servings, snapshot)` |
| `SessionRepository` (port) | Session Repository (persistence adapter) | `createSession`, `loadSession`, `findOpenSession(userId)`, `saveAnswer`, `updateAnswer`, `savePhase`, `saveSwipe`, `savePlanningInputs` |
| `PlanRepository` (port) | Plan Repository (persistence adapter) | `loadSavedRecipeIds(userId)`, `saveDraft(sessionId, plan)`, `savePlan(userId, planId)` |

## UC-04 "Enter meal preferences"

Source: [use-case-specification-1.md](../../task2/requirements/use-cases/use-case-specification-1.md). UC-04 is split into three diagrams:

| Diagram | Content | UC-04 flows |
|---|---|---|
| Sequence Diagram 1 | Start discovery and coarse questions | Steps 1-5, 4a, 5a, 5b |
| Sequence Diagram 2 | Dish cards with health evaluation | Steps 6-8, 4a, 6a, 6b |
| Sequence Diagram 3 | Failure: the LLM provider does not respond | FR-13, NFR-04 during step 6 |

### Sequence Diagram 1: Start discovery and coarse questions

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    box AliceBlue MealSwipe backend (modular monolith, one process)
        participant API as REST API
        participant Discovery as Discovery Module
        participant Profile as Profile Module
        participant Catalog as Recipe Catalog Module
        participant Repo as Session Repository
    end

    Note over User,Repo: Preconditions: user signed in (UC-01), dietary exclusions up to date (UC-02).<br/>Planning inputs are entered and validated in UC-03 (FR-03).

    User->>Client: Start new meal planning (step 1, UC-03)
    Client->>API: POST /sessions {planningInputs} + token
    API->>API: authenticate(token) returns userId (FR-01.2, NFR-17)
    API->>Discovery: startSession(userId, planningInputs)
    Discovery->>Profile: getProfile(userId)
    Profile-->>Discovery: dietary exclusions, default per-meal targets, default cooking-time max
    Discovery->>Discovery: resolveConstraints(): cooking-time max, per-meal targets (FR-03, FR-11)
    Discovery->>Catalog: findEligibleRecipes(exclusions, cookingTimeMax) (step 2, UC-04-1)
    Note right of Catalog: FR-05: recipes that violate an exclusion<br/>or have missing or contradictory<br/>metadata are not eligible
    Catalog-->>Discovery: hard-filtered pool (recipe summaries)
    Discovery->>Repo: createSession(userId, planningInputs)
    Repo-->>Discovery: sessionId

    Note over API,Discovery: Every later request: API authenticates the token, Discovery loads the session<br/>and rejects it if it belongs to another user (FR-01.4, NFR-07)

    loop While the pool is not empty, a question can change the pool and the user has not switched to dish cards (steps 3-5, FR-10)
        Discovery->>Discovery: selectNextQuestion(pool) (step 3)
        Note right of Discovery: Only attributes that some,<br/>but not all candidates have (FR-10)
        Discovery-->>API: question
        API-->>Client: question
        Client-->>User: Show question, e.g. "Noodles today?"
        alt Answer the question (step 4)
            User->>Client: Swipe right/left or press yes/no (NFR-12)
            Client->>API: POST /sessions/{id}/answers {questionId, yes}
            API->>Discovery: answerQuestion(userId, sessionId, questionId, yes)
            Discovery->>Repo: saveAnswer(sessionId, questionId, yes)
            Discovery->>Discovery: narrowPool(answer) (step 5, UC-04-1)
        else Revise an earlier answer (4a)
            User->>Client: Change an earlier answer
            Client->>API: PUT /sessions/{id}/answers/{questionId} {yes}
            API->>Discovery: reviseAnswer(userId, sessionId, questionId, yes)
            Discovery->>Repo: updateAnswer(sessionId, questionId, yes)
            Discovery->>Discovery: recomputePool(hard-filtered pool, all answers) (FR-09)
        else Switch to dish cards (5a)
            User->>Client: Switch to dish cards
            Client->>API: POST /sessions/{id}/dish-cards
            API->>Discovery: switchToDishCards(userId, sessionId)
            Discovery->>Repo: savePhase(sessionId, DISH_CARDS)
        end
    end

    alt Pool is empty (5b, FR-08)
        Discovery-->>API: noRecipesLeft(options)
        API-->>Client: noRecipesLeft(options)
        Client-->>User: Offer: revise answers (4a), change planning inputs (UC-03)<br/>or exclusions (UC-02-1), start a new session
        Note over User,Repo: Hard constraints are not relaxed. UC-04 continues only with the chosen option.
    else Recipes remain
        Note over User,Repo: Continue with step 6 in Sequence Diagram 2
    end
```

**Explanation.**

- The planning inputs from UC-03 are passed to `startSession`. The Discovery Module resolves the active constraints: the cooking-time maximum from the planning inputs, otherwise the profile default (FR-03). The per-meal targets are the plan target divided by X, otherwise the profile per-meal default (FR-11).
- The hard filter (FR-05, UC-04-1) runs in the Recipe Catalog Module before the first question. Answers only narrow this pool. They never relax the dietary exclusions or the cooking-time maximum.
- A "yes" keeps only recipes with the attribute, a "no" removes them. Recipes without the attribute count as not having it (FR-10).
- The persisted session state is the planning inputs, the answers, the phase and the swipes. The pool is not stored. It is derived from the hard-filtered pool and the answers, so a revision (4a) can bring back removed recipes (FR-09). Each decision is stored before the response is sent, so no acknowledged decision is lost (NFR-03).
- The loop condition checks the pool first. An empty pool directly after the hard filter therefore leads to 5b without a question (see also UC-02-1, exception 5b, in Sequence Diagram 5).
- If the planning inputs (Sequence Diagram 4, 3a) or the dietary exclusions (Sequence Diagram 5) change, the Discovery Module recomputes the hard-filtered pool and continues this loop with the existing answers (FR-09).

### Sequence Diagram 2: Dish cards with health evaluation

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    box AliceBlue MealSwipe backend (modular monolith, one process)
        participant API as REST API
        participant Discovery as Discovery Module
        participant Catalog as Recipe Catalog Module
        participant Eval as Health Evaluation Module
        participant LLMA as LLM Evaluator Adapter
        participant Repo as Session Repository
    end
    participant LLM as External LLM Provider

    Note over User,LLM: Starts after Sequence Diagram 1 (end of step 5 or 5a).<br/>The pool is hard-filtered and narrowed by the answers.

    loop Steps 6-8, until the user requests a meal plan
        Discovery->>Discovery: nextUndecidedRecipe(pool, swipes) (FR-07)
        break No undecided recipe remains (6b, FR-08)
            Discovery-->>API: noRecipesLeft(options)
            API-->>Client: noRecipesLeft(options)
            Client-->>User: Offer: revise answers, change inputs or exclusions, start a new session
        end
        Discovery->>Eval: evaluate(recipeId, nutrients, perMealTargets) (UC-04-2)
        Eval->>Eval: rule-based evaluate() (FR-11)
        Eval-->>Discovery: evaluation [source: rule-based]
        Discovery-->>API: dishCard
        API-->>Client: dishCard
        Client-->>User: Show dish card (step 6, FR-06.1, NFR-01)

        par LLM explanation in the background
            opt LLM evaluator configured (FR-06.3, FR-12)
                Eval-)LLMA: evaluate(anonymized nutrients, targets) (NFR-06)
                LLMA-)LLM: HTTPS request (NFR-08, NFR-16)
                LLM--)LLMA: response
                LLMA->>LLMA: validate response format
                LLMA--)Eval: explanation
                Eval->>Eval: add explanation, keep FR-11 classifications (FR-12)
                Eval--)Discovery: evaluationUpdated(recipeId, evaluation [AI-generated])
                Discovery--)API: evaluationUpdated
                API--)Client: event evaluationUpdated
                Client-->>User: Update evaluation on the card
            end
            Note right of LLM: Failure case:<br/>Sequence Diagram 3
        and User decision
            alt Like or dislike (step 7)
                User->>Client: Swipe right/left or press like/dislike (NFR-12)
                Client->>API: POST /sessions/{id}/swipes {recipeId, liked}
                API->>Discovery: recordSwipe(userId, sessionId, recipeId, liked)
                Discovery->>Repo: saveSwipe(sessionId, recipeId, liked)
                Repo-->>Discovery: ok
            else Open recipe details (6a)
                User->>Client: Open recipe details
                Client->>API: GET /recipes/{recipeId}
                API->>Catalog: getRecipeDetails(recipeId)
                Catalog-->>API: ingredients with quantities and units, instructions, attribution
                API-->>Client: recipe details
                Client-->>User: Show details (FR-06.2, NFR-16)
            else Revise an earlier answer (4a, FR-10)
                User->>Client: Change an earlier answer
                Note over User,Repo: reviseAnswer as in Sequence Diagram 1, then continue with step 3
            end
        end
    end

    opt User requests a meal plan (step 8)
        User->>Client: Request meal plan
        Note over User,LLM: Continues in UC-05 "Generate meal plan" (Sequence Diagram 4)
    end
```

**Explanation.**

- The dish card contains name, cooking time, per-serving calories and protein, the estimated per-serving cost or a missing-price notice, the allergens, the health evaluation and the source attribution (FR-06.1, FR-04.2, NFR-16).
- The card is shown with the rule-based evaluation without waiting for the LLM (NFR-01). The `par` fragment shows that the user can swipe while the LLM request is still running (FR-06.3). The Web Client ignores an `evaluationUpdated` event for a card that is no longer shown.
- The Discovery Module only calls `HealthEvaluation.evaluate` and forwards `evaluationUpdated`. It does not know whether an LLM evaluator is configured. The rule-based evaluator and the LLM Evaluator Adapter implement the same `HealthEvaluator` port (FR-12). Selecting an evaluator is configuration only, without client or planner changes (NFR-09).
- The LLM only adds an explanation. Classifications, nutrition values and eligibility always come from the rule-based evaluation and the catalog (FR-12, NFR-14). The LLM Evaluator Adapter receives only anonymized nutrient values and targets (NFR-06) and enforces the configured rate limit (NFR-16).
- A decided recipe is not shown again in the session (FR-07). After 6a the recipe is still undecided, so the next iteration shows the same card again. The Health Evaluation Module can reuse its evaluation for the same recipe and targets.
- After 6b (`break`), the user can choose one of the FR-08 options or still request a meal plan with the existing likes (step 8).

### Sequence Diagram 3: Failure - the LLM provider does not respond

This is the failure scenario required by Task 4. It refines the `opt` fragment of Sequence Diagram 2 when the external LLM fails.

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    box AliceBlue MealSwipe backend (modular monolith, one process)
        participant API as REST API
        participant Discovery as Discovery Module
        participant Eval as Health Evaluation Module
        participant LLMA as LLM Evaluator Adapter
    end
    participant LLM as External LLM Provider

    Note over User,LLM: LLM evaluator configured. Same start as step 6 in Sequence Diagram 2.

    Discovery->>Eval: evaluate(recipeId, nutrients, perMealTargets)
    Eval->>Eval: rule-based evaluate() (FR-11)
    Eval-->>Discovery: evaluation [source: rule-based]
    Discovery-->>API: dishCard
    API-->>Client: dishCard
    Client-->>User: Show dish card with rule-based evaluation (NFR-01)

    Eval-)LLMA: evaluate(anonymized nutrients, targets) (NFR-06)
    LLMA->>LLMA: checkRateLimit() (NFR-16)
    alt Rate limit reached
        LLMA--)Eval: failed(RATE_LIMITED)
    else Request sent
        LLMA-)LLM: HTTPS request with 3 s timeout (NFR-04)
        alt No response within 3 s
            LLMA->>LLMA: cancel request after 3 s
            LLMA--)Eval: failed(TIMEOUT)
        else Connection error or rejected request
            LLM--)LLMA: error
            LLMA--)Eval: failed(UNAVAILABLE)
        else Malformed or invalid response
            LLM--)LLMA: response
            LLMA->>LLMA: validate response format
            LLMA--)Eval: failed(INVALID_RESULT)
        end
    end
    Eval->>Eval: fallback: keep rule-based result, label "rule-based (AI unavailable)" (FR-13)
    Eval--)Discovery: evaluationUpdated(recipeId, evaluation [rule-based (AI unavailable)])
    Discovery--)API: evaluationUpdated
    API--)Client: event evaluationUpdated
    Client-->>User: Label changes to "rule-based (AI unavailable)" within 4 s (NFR-04)

    Note over User,Discovery: Meanwhile likes, dislikes and the meal plan (UC-05) work without the LLM (FR-13, NFR-01, NFR-02)
    Note right of LLM: A late response after<br/>the timeout is discarded
```

**Explanation.**

- The user never waits for the LLM. The card is already shown with the rule-based evaluation. A failure only changes the source label (FR-13).
- The LLM Evaluator Adapter stops waiting after at most 3 s. The fallback reaches the client within 4 s of the evaluation request (NFR-04).
- All four failure types from the NFR-04 verification lead to the same fallback: timeout, connection error, rejected request (including the local rate limit, NFR-16) and malformed response.
- The failure stays inside the LLM Evaluator Adapter and the Health Evaluation Module. The Discovery Module and the Web Client handle `evaluationUpdated` the same way as in Sequence Diagram 2. Discovery and planning do not depend on the LLM (FR-13).

### Traceability UC-04 to diagrams

| UC-04 flow | Diagram | Main interaction | Requirements |
|---|---|---|---|
| Preconditions | 1 | Note, `authenticate`, ownership check | FR-01.2, FR-01.4, NFR-07, NFR-17 |
| Step 1 | 1 | `startSession(userId, planningInputs)` | FR-03 |
| Step 2 | 1 | `findEligibleRecipes` | FR-05, NFR-14 |
| Steps 3-5 | 1 | `selectNextQuestion`, `answerQuestion`, `narrowPool` | FR-07, FR-10, NFR-01, NFR-12 |
| 4a | 1, 2 | `reviseAnswer`, `recomputePool` | FR-09, FR-10 |
| 5a | 1 | `switchToDishCards` | FR-10 |
| 5b | 1 | `noRecipesLeft` after the loop | FR-08 |
| Step 6 | 2, 3 | `evaluate`, `dishCard`, `evaluationUpdated` | FR-06.1, FR-06.3, FR-11, FR-12, FR-13, NFR-01, NFR-04, NFR-06, NFR-16 |
| 6a | 2 | `getRecipeDetails` | FR-06.2, NFR-16 |
| 6b | 2 | `break` with `noRecipesLeft` | FR-07, FR-08 |
| Step 7 | 2 | `recordSwipe`, `saveSwipe` | FR-07, NFR-03, NFR-12 |
| Step 8 | 2 | Request meal plan, continues in Sequence Diagram 4 | FR-14 |

## UC-05 "Generate meal plan"

Source: [use-case-specification-2.md](../../task2/requirements/use-cases/use-case-specification-2.md) (main scenario steps 1-5, alternatives 3a, 5a, exceptions 2b, 3b). Included: UC-05-1 "Rank meal plans", UC-05-2 "Ensure varying meal plan".

### Sequence Diagram 4: Generate, show and save a meal plan

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    box AliceBlue MealSwipe backend (modular monolith, one process)
        participant API as REST API
        participant Planner as Meal Planning Module
        participant Discovery as Discovery Module
        participant Catalog as Recipe Catalog Module
        participant Eval as Health Evaluation Module
        participant Shop as Shopping List Module
        participant PlanRepo as Plan Repository
        participant SessRepo as Session Repository
    end

    Note over User,SessRepo: Preconditions: user signed in (UC-01), likes recorded in the open session (UC-04, Sequence Diagram 2).<br/>Authentication and ownership check as in Sequence Diagram 1. No LLM is involved (FR-13, FR-14).

    User->>Client: Request meal plan (step 1)
    Client->>API: POST /sessions/{id}/meal-plan
    API->>Planner: generatePlan(userId, sessionId)
    Planner->>Discovery: getPlanningContext(userId, sessionId)
    Note right of Discovery: Checks the owner. Applies the current<br/>hard filter to the likes (FR-05, FR-09)
    Discovery-->>Planner: liked and still eligible recipes, X, S, budget, plan targets
    Planner->>PlanRepo: loadSavedRecipeIds(userId) (UC-05-2)
    PlanRepo-->>Planner: recipe IDs in saved plans
    Planner->>Catalog: getPriceSnapshot(ingredientIds of the liked recipes) (FR-20)
    Catalog-->>Planner: one snapshot of the catalog unit prices

    loop For each combination of X distinct liked recipes (step 2, FR-14)
        Planner->>Shop: estimateCost(recipes, S, snapshot) (FR-19, FR-20)
        Shop-->>Planner: total cost or incomplete pricing
        Planner->>Planner: reject if budget active and (pricing incomplete or cost above budget)
        Planner->>Planner: rank: nutrient deviation, cost, variety, cooking time, recipe IDs (UC-05-1, FR-15)
    end

    alt No compliant plan found (2b, FR-16)
        Planner->>Planner: detectCause(), e.g. fewer eligible likes than X or budget below cheapest plan
        Planner-->>API: noPlan(cause, options)
        API-->>Client: noPlan(cause, options)
        Client-->>User: Show cause. Offer further discovery (UC-04) or changing the inputs
    else Best-ranked plan found
        Planner->>Eval: evaluatePlan(totals per person, plan targets) (FR-18)
        Eval-->>Planner: plan total, deviation, within 10 % per active target [rule-based]
        Planner->>Shop: createShoppingList(recipes, S, snapshot) (step 4, FR-19, FR-20)
        Shop-->>Planner: lines with total quantity and unit, line costs, total or missing-price notice
        Planner->>PlanRepo: saveDraft(sessionId, plan with shopping list and snapshot)
        PlanRepo-->>Planner: planId
        Planner-->>API: plan summary and shopping list
        API-->>Client: plan summary and shopping list
        Client-->>User: Show plan summary (step 3, FR-17, FR-18) and priced shopping list (UC-06)
        opt A price is missing (3b, FR-20)
            Note over User,Shop: Missing-price notice instead of a total. No budget claim.
        end

        alt Save the plan (step 5)
            User->>Client: Save plan
            Client->>API: POST /meal-plans/{planId}/save
            API->>Planner: savePlan(userId, planId)
            Planner->>PlanRepo: savePlan(userId, planId) (FR-21)
            Note right of PlanRepo: Keeps recipes, servings, settings,<br/>nutrition, shopping list and<br/>price snapshot (FR-22, NFR-05)
            PlanRepo-->>Planner: ok
            Planner-->>API: saved
            API-->>Client: saved
            Client-->>User: Plan is in the plan history (UC-07)
        else Do not save (5a)
            User->>Client: Leave the plan unsaved
            Note over User,SessRepo: The draft is not added to the history and is not used for variety (FR-21)
        else Like more recipes (3a)
            User->>Client: Back to dish cards
            Note over User,SessRepo: switchToDishCards as in Sequence Diagram 1 (5a), then Sequence Diagram 2
        else Change the planning inputs (3a, UC-03)
            User->>Client: Change X, S, cooking-time max, targets or budget
            Client->>API: PUT /sessions/{id}/planning-inputs {planningInputs}
            API->>Discovery: updatePlanningInputs(userId, sessionId, planningInputs)
            Discovery->>Discovery: validate (FR-03) and resolveConstraints()
            Discovery->>SessRepo: savePlanningInputs(sessionId, planningInputs)
            Discovery->>Catalog: findEligibleRecipes(exclusions, cookingTimeMax)
            Catalog-->>Discovery: hard-filtered pool
            Discovery->>Discovery: recomputePool(pool, answers), keep swipes (FR-09)
            Discovery-->>API: updated
            API-->>Client: updated
            Note over User,SessRepo: Continue with step 3 in Sequence Diagram 1 or request the plan again (step 1)
        end
    end
```

**Explanation.**

- The Meal Planning Module does not read the swipe session directly. It asks the Discovery Module through `DiscoveryQuery`. The Discovery Module checks the owner and returns only likes that are still eligible under the current hard constraints (FR-05, FR-14).
- One price snapshot is taken before the search. The same snapshot is used for the budget check, the ranking and the shopping list, so the plan cost and the shopping-list total are identical (FR-20, NFR-13).
- The cost of a candidate plan is calculated by the Shopping List Module with the same aggregation and half-up rounding as the shopping list (FR-19, FR-20). With an active budget, incompletely priced plans and plans above the budget are rejected (FR-14).
- Ranking (UC-05-1) applies the FR-15 criteria in order. The saved recipe IDs from the Plan Repository are used for the variety criterion (UC-05-2). Plans with incomplete pricing are ranked after completely priced plans for the cost criterion (assumption, FR-15 does not define this case).
- The ≤ 10 % classification for plan targets is done by the Health Evaluation Module, so recipes (FR-11) and plans (FR-18) use the same rule. `evaluatePlan` is always rule-based, so planning never waits for the LLM (FR-13, NFR-02).
- FR-16: "No compliant plan exists" is only stated if the loop has checked all combinations. Otherwise the system says that no compliant plan was found and names the detected cause.
- The generated plan is stored as a draft so that saving (step 5) and the shopping list (UC-06) refer to the same plan and snapshot. Only `savePlan` adds it to the history (FR-21).
- Changing the planning inputs (3a) uses the new `updatePlanningInputs` operation. The pool and the per-meal targets are recomputed before the next question, card or plan (FR-09). Existing swipes are kept. Likes that are no longer eligible are filtered by `getPlanningContext`.

### Traceability UC-05 to diagrams

| UC-05 flow | Diagram | Main interaction | Requirements |
|---|---|---|---|
| Preconditions | 2, 4 | `recordSwipe`, `getPlanningContext` | FR-01.4, FR-07, NFR-07 |
| Step 1 | 4 | `generatePlan(userId, sessionId)` | FR-14 |
| Step 2 (UC-05-1, UC-05-2) | 4 | `loadSavedRecipeIds`, `getPriceSnapshot`, `estimateCost`, `rank` | FR-14, FR-15, NFR-02 |
| Step 3 | 4 | `evaluatePlan`, plan summary | FR-17, FR-18, NFR-13 |
| Step 4 | 4 | `createShoppingList` | FR-19, FR-20, NFR-13 |
| Step 5 | 4 | `savePlan` | FR-21, FR-22, NFR-05 |
| 2b | 4 | `noPlan(cause, options)` | FR-16 |
| 3a | 4, 1, 2 | `switchToDishCards`, `updatePlanningInputs` | FR-03, FR-09 |
| 3b | 4 | missing-price notice | FR-04.2, FR-20 |
| 5a | 4 | draft not saved | FR-21 |

## UC-02-1 "Set hard filters (dietary, cooking time, ...)"

Source: [use-case-specification-3.md](../../task2/requirements/use-cases/use-case-specification-3.md) (main scenario steps 1-5, alternative 4a, exception 5b).

### Sequence Diagram 5: Set dietary exclusions and update an open session

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    box AliceBlue MealSwipe backend (modular monolith, one process)
        participant API as REST API
        participant Profile as Profile Module
        participant Catalog as Recipe Catalog Module
        participant Discovery as Discovery Module
        participant SessRepo as Session Repository
    end

    Note over User,SessRepo: Preconditions: user signed in (UC-01a) or registering (UC-01b).<br/>Authentication as in Sequence Diagram 1. The profile is read and written only for this userId.

    User->>Client: Open dietary exclusions (UC-02)
    Client->>API: GET /profile/dietary-exclusions
    API->>Profile: getDietaryExclusions(userId)
    Profile-->>API: diet type, allergen groups, excluded ingredients
    API-->>Client: current exclusions
    Client-->>User: Show current exclusions (step 1)

    User->>Client: Select diet type: no restriction, vegetarian or vegan (step 2)
    User->>Client: Select allergen groups of the 14 EU groups (step 3)
    loop Edit excluded ingredients (step 4, 4a)
        alt Add an ingredient (step 4)
            User->>Client: Search ingredient, e.g. "coriander"
            Client->>API: GET /ingredients?query=coriander
            API->>Catalog: searchIngredients(query)
            Catalog-->>API: matching catalog ingredients
            API-->>Client: matching catalog ingredients
            User->>Client: Add ingredient to the list
        else Remove an ingredient (4a)
            User->>Client: Remove ingredient from the list
        end
    end

    User->>Client: Save
    Client->>API: PUT /profile/dietary-exclusions {dietType, allergenGroups, ingredientIds}
    API->>Profile: updateDietaryExclusions(userId, exclusions)
    Profile->>Profile: validate: one diet type, only the 14 groups, only catalog ingredients (FR-02.1)
    alt Invalid selection
        Profile-->>API: rejected(field, reason)
        API-->>Client: rejected(field, reason)
        Client-->>User: Name the field and the reason. Keep the last saved exclusions.
    else Valid selection
        Profile->>Profile: save exclusions (step 5)
        Profile->>Discovery: DietaryExclusionsChanged(userId, exclusions) [in-process event]
        Discovery->>SessRepo: findOpenSession(userId)
        SessRepo-->>Discovery: open session or none
        opt Open session exists (FR-09)
            Discovery->>Catalog: findEligibleRecipes(exclusions, cookingTimeMax of the session)
            Note right of Catalog: Same hard filter as in<br/>Sequence Diagram 1 (FR-05)
            Catalog-->>Discovery: hard-filtered pool
            Discovery->>Discovery: recomputePool(pool, answers)
        end
        Discovery-->>Profile: handled
        Profile->>Catalog: findEligibleRecipes(exclusions, no cooking-time max)
        Catalog-->>Profile: eligible recipes
        alt No eligible recipe remains (5b)
            Profile-->>API: saved, warning NO_ELIGIBLE_RECIPE
            API-->>Client: saved, warning NO_ELIGIBLE_RECIPE
            Client-->>User: Exclusions saved. No recipe in the catalog matches them.
        else Eligible recipes remain
            Profile-->>API: saved
            API-->>Client: saved
            Client-->>User: Exclusions saved (step 5)
        end
    end

    Note over User,SessRepo: During discovery an empty pool leads to noRecipesLeft (UC-04 5b, Sequence Diagram 1). Exclusions are never relaxed.
```

**Explanation.**

- The Profile Module owns the dietary exclusions (FR-02.1). It publishes `DietaryExclusionsChanged` and does not depend on the Discovery Module. The Discovery Module subscribes and recomputes the pool of the user's open session before the request returns. The next question, dish card or plan therefore uses the new exclusions (FR-09, UC-02-1 step 5).
- Both the open session and the 5b check use the same `findEligibleRecipes` of the Recipe Catalog Module. There is only one implementation of the hard filter, including the rule that missing or contradictory metadata makes a recipe ineligible (FR-05, NFR-14).
- The 5b check uses only the dietary exclusions, because UC-02-1 5b refers to them. The cooking-time maximum of a session can make the pool empty later. This is handled during discovery (UC-04 5b).
- In 5b the exclusions are still saved. The user is informed, and the system never relaxes the exclusions to find recipes (FR-08, NFR-14).
- Ingredient search uses catalog ingredients only, so every excluded ingredient can be matched against the recipe ingredient lines (FR-02.1).
- The diagram also applies during registration (UC-01b), when the profile is created. In that case no open session exists, so the `opt` fragment is skipped.

### Traceability UC-02-1 to diagrams

| UC-02-1 flow | Diagram | Main interaction | Requirements |
|---|---|---|---|
| Preconditions | 5, 1 | authentication, profile only for `userId` | FR-01.4, NFR-07 |
| Step 1 | 5 | `getDietaryExclusions` | FR-02.1 |
| Steps 2-3 | 5 | selection in the Web Client | FR-02.1, NFR-12 |
| Step 4, 4a | 5 | `searchIngredients`, edit list | FR-02.1 |
| Step 5 | 5 | `updateDietaryExclusions`, `DietaryExclusionsChanged`, `recomputePool` | FR-02.1, FR-05, FR-09 |
| 5b (saving) | 5 | `findEligibleRecipes`, warning `NO_ELIGIBLE_RECIPE` | FR-08, NFR-14 |
| 5b (discovery) | 1, 2 | `noRecipesLeft` | FR-08 |
