# Behavioral View

This view shows how the MealSwipe components interact at runtime. The participants are components of the modular monolith (ports and adapters), see NFR-09 and NFR-10. Their names must match the structural view.

Notation: `->>` synchronous call, `-->>` return, `-)` asynchronous message.

## Sequence Diagram 1: UC-04 "Enter meal preferences"

Source: [use-case-specification-1.md](../../task2/requirements/use-cases/use-case-specification-1.md) (main scenario steps 1-8, alternatives 4a, 5a, 6a, exception 5b/6b).

```mermaid
sequenceDiagram
    actor User
    participant Client as Web Client
    participant Discovery as Discovery Service
    participant Profile as Profile Service
    participant Catalog as Recipe Catalog
    participant Eval as Health Evaluator
    participant LLM as LLM Adapter
    participant DB as Database

    Note over User,DB: Preconditions: user signed in (UC-01), filters up to date (UC-02)

    User->>Client: Start new meal planning (UC-03)
    Client->>Discovery: startDiscovery(sessionId)
    activate Discovery
    Discovery->>Profile: getDietaryExclusions(userId)
    Profile-->>Discovery: dietType, allergens, excluded ingredients
    Discovery->>Catalog: findEligibleRecipes(exclusions, maxCookingTime)
    Note right of Catalog: Hard filter UC-04-1 / FR-05
    Catalog-->>Discovery: candidate pool
    Discovery->>DB: saveCandidatePool(sessionId, pool)

    loop Until no question can change the pool (steps 3-5, FR-10)
        Discovery->>Discovery: selectNextQuestion(pool)
        Discovery-->>Client: coarse question
        Client-->>User: Show question, e.g. "Noodles today?"
        alt Answer question (step 4)
            User->>Client: Swipe right/left or yes/no button
            Client->>Discovery: answerQuestion(questionId, yes)
            Discovery->>DB: saveAnswer(sessionId, questionId, yes)
            Discovery->>Discovery: narrowPool(answer) (UC-04-1)
        else Revise earlier answer (4a)
            User->>Client: Change earlier answer
            Client->>Discovery: reviseAnswer(questionId, yes)
            Discovery->>DB: updateAnswer(sessionId, questionId, yes)
            Discovery->>Discovery: recomputePool(all answers) (FR-09)
        else Switch to dish cards (5a)
            User->>Client: Switch to dish cards
            Client->>Discovery: skipQuestions()
        end
        break Pool is empty (5b, FR-08)
            Discovery-->>Client: noRecipesLeft(options)
            Client-->>User: Offer to revise answers, change inputs or exclusions, or start new session
        end
    end

    loop Until user requests a meal plan (steps 6-8)
        Discovery->>Discovery: nextUndecidedRecipe(pool)
        break No undecided recipe left (6b, FR-08)
            Discovery-->>Client: noRecipesLeft(options)
            Client-->>User: Offer to revise answers, change inputs or exclusions, or start new session
        end
        Discovery->>Eval: evaluate(nutrients, activeTargets) (UC-04-2)
        Eval->>Eval: ruleBasedEvaluation() (FR-11)
        Eval-->>Discovery: health evaluation [rule-based]
        Discovery-->>Client: dish card (name, time, kcal, protein, cost, allergens, evaluation)
        Client-->>User: Show dish card (NFR-01: under 200 ms)

        opt LLM evaluator enabled (FR-06.3, FR-12)
            Discovery-)Eval: requestExplanation(recipeId, activeTargets)
            Eval-)LLM: explain(anonymized nutrients, targets) (NFR-06)
            alt Valid answer within 3 s
                LLM--)Eval: explanation
                Eval--)Discovery: health evaluation [AI-generated]
            else Timeout, error or invalid answer (FR-13, NFR-04)
                Eval--)Discovery: health evaluation [rule-based (AI unavailable)]
            end
            Discovery--)Client: updateEvaluation(recipeId, evaluation)
            Client-->>User: Update evaluation on card
        end

        alt Like or dislike (step 7)
            User->>Client: Swipe right/left or like/dislike button
            Client->>Discovery: recordSwipe(recipeId, liked)
            Discovery->>DB: saveSwipe(sessionId, recipeId, liked)
            Discovery-->>Client: ok
        else Open recipe details (6a)
            User->>Client: Open recipe details
            Client->>Discovery: getRecipeDetails(recipeId)
            Discovery->>Catalog: getRecipe(recipeId)
            Catalog-->>Discovery: ingredients with quantities, instructions
            Discovery-->>Client: recipe details
            Client-->>User: Show ingredients and instructions
        end
    end

    User->>Client: Request meal plan
    Client->>Discovery: generateMealPlan(sessionId)
    deactivate Discovery
    Note over Client,DB: Continues in UC-05 "Generate meal plan"
```

**Explanation.**

- The Discovery Service controls the swipe session. It is the only component the Web Client calls for UC-04.
- The hard filter (FR-05) runs in the Recipe Catalog before any question or dish card. Answers and swipes only narrow this pool. They never relax the dietary exclusions or the cooking-time maximum.
- Every answer, revision and swipe is stored in the Database before the next step, so the session state survives a reload (FR-07).
- The dish card is shown with the rule-based evaluation without waiting for the LLM (NFR-01). The LLM result arrives asynchronously and replaces it. If the LLM fails or takes longer than 3 s, the card keeps the rule-based result with the label "rule-based (AI unavailable)" (FR-13, NFR-04).
- The LLM Adapter receives only anonymized nutrient values and targets, no user data (NFR-06).