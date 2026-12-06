# MealSwipe — Functional Requirements (Task 7)

Specified according to IEEE Std 830-1998, section 3.2 (organized by feature). Each requirement has a unique ID, a priority (*Core* = minimum deliverable, *Extension* = PIBA weeks 8–10), and a trace (*Trace:* use cases · goal model elements · stakeholders) to the use cases ([use-case-diagram.md](../models/use-case-diagram.md)), the goal model ([goal-model.md](../models/goal-model.md)), and the stakeholders. Goal model IDs (G-nn, QG-nn, T-nn) are the provisional IDs defined in section 1.3 of [traceability-matrix.md](../traceability/traceability-matrix.md), which also lists all change requests (I-nn). Requirements without a goal or use case are tracked there as open issues.

**ID convention:** Requirements that were split keep their original number with a sub-ID (FR-01.1, FR-01.2, …), so references to the original group (for example "FR-01" in the NFRs) still apply. Retired IDs are not reused.

## Terms

| Term | Meaning |
|---|---|
| Recipe | A catalog entry with ingredients, instructions, nutrition, and prices. Used for the domain object throughout. |
| Dish card | The presentation of one recipe during discovery that the user likes or dislikes. |
| Meal | One of the X slots in a meal plan, filled by one recipe. |
| Coarse question | A yes/no question about a recipe attribute (for example "Noodles today?"), asked before dish cards. |
| Dietary exclusions | The profile settings diet type, excluded allergens, and excluded ingredients (FR-02.1). |
| Hard constraints | Dietary exclusions, the active cooking-time maximum, and an active budget. They are never relaxed automatically. |
| Eligible recipe | A recipe that satisfies all hard constraints with complete metadata (FR-06). |
| Health evaluation | The comparison of a recipe's or plan's calories and protein with the active targets (FR-12, FR-13). |

---

## 1. Accounts and profile

**FR-01.1 — Register account (Core).** The system shall let a user register with an e-mail address that is not yet registered and a password of at least 10 characters. A duplicate e-mail address or an invalid password shall be rejected with a message that names the field and the reason.
*Trace:* UC-01b · – (no goal yet, I-10) · EU, REG

**FR-01.2 — Sign in (Core).** The system shall let a registered user sign in with e-mail address and password and establish an authenticated session. A wrong combination shall be rejected without revealing which of the two was wrong.
*Trace:* UC-01a · – (no goal yet, I-10) · EU, REG

**FR-01.3 — Sign out (Core).** The system shall let a signed-in user sign out. Afterwards, requests with that session shall be treated as unauthenticated.
*Trace:* UC-01 · – (no goal yet, I-10) · EU, REG

**FR-01.4 — Owner-only access (Core).** The system shall allow access to a user's profile, swipe sessions, saved plans, plan history, shopping lists, and gamification progress only to that authenticated user.
*Trace:* UC-01 · – (no goal yet, I-10) · EU, HC, DR, REG

**FR-01.5 — Delete account (Core).** After an explicit confirmation, the system shall delete the authenticated user's account together with the profile, swipe sessions, saved plans, shopping lists, and gamification progress. The deleted credentials shall no longer allow signing in.
*Trace:* UC-02 · – (no goal yet, I-10) · REG

**FR-02.1 — Dietary exclusions (Core).** The system shall save, display, and update the user's dietary exclusions: one diet type (no restriction, vegetarian, vegan), any subset of the 14 allergen groups of EU Regulation 1169/2011 Annex II, and any number of catalog ingredients. They shall be restored in later sessions. Medical diets are out of scope.
*Trace:* UC-02, UC-02-1 · T-01 · DR

**FR-02.2 — Profile defaults (Core).** The system shall save, display, and update the user's default per-meal calorie and protein targets and a default cooking-time maximum, all optional, and restore them in later sessions.
*Trace:* UC-02, UC-02-1, UC-02-2 · QG-02, T-01 · HC

## 2. Planning inputs

**FR-03 — Planning inputs and validation (Core).** The system shall accept the following inputs for a new meal planning:
- number of meals X, a whole number from 1 to 14;
- servings S, a whole number from 1 to 10, default 1;
- optionally a cooking-time maximum in whole minutes greater than 0, defaulting to the profile value (FR-02.2);
- optionally calorie and protein targets per person for the whole plan, positive numbers, defaulting to X times the profile per-meal targets;
- optionally a budget in EUR, at least 0, with at most two decimals.

An input that is not a number, not finite, or out of range shall be rejected with a message naming the field and the permitted values, and the last valid values shall be kept. *(Merges former FR-04, I-01.)*
*Trace:* UC-03, UC-02-1 · G-01, T-01 · EU, HC, BC

**FR-04 — Retired.** Merged into FR-03 in iteration 1 (I-01).

## 3. Recipe catalog

**FR-05.1 — Recipe import (Core).** The system shall import recipes through catalog adapters. Required fields per recipe: unique ID, name, instructions, servings, cooking time, ingredient lines (ingredient, quantity, unit), diet type tags, allergen declarations, per-serving calories and protein, and source and licence attribution. Optional fields: preference attributes (for example "pasta", "spicy"). A record with a missing required field or an invalid value shall be rejected and reported with its ID and the field.
*Trace:* UC-04 (actor Recipe catalog) · – (no goal yet, I-10) · EXT, DEV

**FR-05.2 — Ingredient prices (Core).** The system shall import catalog prices in EUR per unit of an ingredient. A missing price shall be reported but shall not prevent the import or the display of the recipe. A recipe with a missing ingredient price shall be marked as incompletely priced.
*Trace:* UC-04 (actor Recipe catalog) · – (no goal yet, I-10) · EXT, BC

## 4. Discovery

**FR-06 — Hard filtering (Core).** Before selecting questions, showing dish cards, or generating plans, the system shall exclude every recipe that violates the dietary exclusions (FR-02.1) or the active cooking-time maximum (FR-03). A recipe whose metadata is missing or contradictory for an active exclusion shall be treated as not eligible. Preferences, gamification, and evaluator output shall not override this.
*Trace:* UC-02-1, UC-04-1 · T-01 · DR

**FR-07.1 — Dish card (Core).** For each recipe in discovery, the system shall show the name, cooking time, per-serving calories and protein, the estimated per-serving cost (or a missing-price notice), the declared allergens, the health evaluation, and the required source attribution.
*Trace:* UC-04, UC-04-3, UC-05 · QG-01 · EU, HC, BC, DR, EXT

**FR-07.2 — Recipe details (Core).** On request, the system shall show a recipe's ingredients with quantities and units and its instructions.
*Trace:* UC-04 · QG-01 · EU

**FR-07.3 — Asynchronous evaluation display (Extension, with FR-13).** When the LLM evaluator is enabled, the system shall show the dish card immediately with the rule-based evaluation and replace it with the LLM result when that arrives.
*Trace:* UC-04-3 · QG-01 · EU

**FR-08 — Session decisions (Core).** The system shall record the user's coarse-question answers and recipe likes/dislikes in the current session. A right swipe or the yes/like control means yes/like; a left swipe or the no/dislike control means no/dislike. A decided recipe shall not be shown again as undecided in that session.
*Trace:* UC-04 · QG-01, T-01 · EU

**FR-09 — No remaining choices (Core).** When no candidate or no undecided recipe remains, the system shall say so and offer to revise answers, change planning inputs or exclusions, or start a new session. It shall not relax hard constraints and shall not repeat decided recipes.
*Trace:* UC-04 · QG-01 · EU, DR

**FR-10 — Changed inputs (Core).** After a coarse-question answer, a dietary exclusion, a profile default, or a planning input changes, the system shall recompute the candidate pool and the affected health evaluations before the next question, dish card, or plan. Saved plans shall keep their original settings.
*Trace:* UC-02, UC-04 · – (no goal yet, I-10) · EU

**FR-11 — Coarse questions (Core).** Before dish cards, the system shall ask coarse yes/no questions about preference attributes of the candidate recipes. After "yes", only candidates with the attribute shall remain; after "no", candidates with the attribute shall be removed. Recipes without the attribute count as not having it. The system shall not ask a question whose answer cannot change the candidate pool. The user shall be able to revise any answer and to switch to dish cards at any time. When no question can change the pool, the system shall switch to dish cards (or FR-09). *(Algorithm details removed, I-02. Kept Core despite the PIBA schedule, I-31.)*
*Trace:* UC-04, UC-04-1 · QG-01, QG-03, T-01 · EU

## 5. Health evaluation

**FR-12 — Rule-based health evaluation (Core).** The system shall compare a recipe's per-serving calories and protein with each active per-meal target: the plan target divided by X, or the profile per-meal target when no plan target is set. It shall show the actual value, the target, the classification, and a short explanation. A value within 10 % relative deviation (≤ 10 %) shall be classified *within target*, otherwise *below* or *above target*. Without an active target, the system shall show the nutrition values without a classification.
*Trace:* UC-04-3 · QG-02 · HC, NUT

**FR-13 — LLM health explanation (Extension).** The system shall support an LLM evaluator behind the same evaluator interface as FR-12. It shall add a natural-language explanation based on the per-serving values and the active targets. It shall not change catalog nutrition values, FR-12 classifications, hard constraints, or plan calculations.
*Trace:* UC-04-3 · QG-02 · HC, NUT, EXT

**FR-14 — AI fallback (Extension, required with FR-13).** When the LLM times out, is unavailable, rejects the request, or returns an invalid result, the system shall show the rule-based evaluation. Every evaluation shall be labelled with its source: "rule-based", "AI-generated", or "rule-based (AI unavailable)". Discovery and planning shall not depend on the LLM.
*Trace:* UC-04-3 · – (no goal yet, I-10) · EU, DEV

## 6. Meal plan

**FR-15 — Meal-plan generation (Core).** On request, the system shall generate a plan of exactly X distinct recipes, each liked in the current session and still eligible, with S servings each. With an active budget, the plan's estimated total cost shall not exceed it, and incompletely priced recipes shall not be used. Generation shall work without an LLM.
*Trace:* UC-04-2, UC-05 (conflict, I-22) · G-01, T-02 · EU, BC

**FR-16 — Plan ranking (Core).** Among the plans that satisfy all hard constraints, the system shall choose by these criteria in order: (1) lowest mean relative absolute deviation from the active nutrient targets (0 if none are active), (2) lowest estimated total cost, (3) fewest recipes that occur in the user's saved plans, (4) lowest total cooking time. A remaining tie shall be broken by the lexicographically smallest sorted list of recipe IDs. *(Order kept for verifiability; I-03 not applied, to discuss.)*
*Trace:* UC-04-2, UC-04-4 · QG-02, T-02 · HC, BC, DR

**FR-17 — Unfulfilled plan request (Core).** When no compliant plan is found, the system shall name the detected cause (for example fewer eligible liked recipes than X, or a budget below the cheapest plan found) and offer further discovery or changing the inputs. It shall not state that no compliant plan exists unless all combinations were checked.
*Trace:* UC-04 · G-01 · EU

**FR-18 — Plan summary (Core).** The system shall show the plan's recipes, servings, cooking times, calorie and protein totals per person, and the estimated total cost (or a missing-price notice).
*Trace:* UC-05 · G-01, QG-03 · EU, HC, BC

**FR-19 — Target deviations (Core).** For each active nutrient target, the system shall show the plan total, the deviation, and whether it is within 10 % (≤ 10 %). Unmet nutrient targets shall not relax hard constraints.
*Trace:* – · QG-02 · HC

## 7. Shopping list

**FR-20 — Shopping-list aggregation (Core).** The system shall derive the shopping list from the plan. Each recipe's quantities shall be scaled by S divided by the recipe's original servings. Identical ingredients with the same unit, or with compatible metric units (g/kg, ml/l), shall be combined into one line with name, total quantity, and unit.
*Trace:* UC-05, UC-06 · G-02, T-04 · EU

**FR-21 — Shopping-list pricing (Core).** The system shall price each list line with one snapshot of the catalog unit prices, round each line half-up to whole cents, and use the sum of the lines as shopping-list total, plan cost, and for the budget check. Costs shall be labelled as estimates. With a missing price, the system shall show a missing-price notice instead of a total and make no budget claim. *(Rounding kept because NFR-13 depends on it; I-04 not applied, to discuss.)*
*Trace:* UC-05, UC-06 · G-02, T-04 · BC, EU

## 8. History and engagement

**FR-22 — Save plan (Core).** On request, the system shall save the generated plan with its shopping list and price snapshot to the user's history. The recipes in saved plans are used for the variety criterion of FR-16.
*Trace:* UC-04-4, UC-07 · QG-02 · EU, HC

**FR-23 — Reopen plans (Core).** The system shall reopen the user's saved plans with their original recipes, servings, settings, nutrition values, shopping list, and price snapshot.
*Trace:* UC-07 · – (no goal yet, I-10) · EU

**FR-24 — Gamification (Extension).** From the saved plans, the system shall compute and, on request, show: the planning streak (consecutive calendar weeks with at least one saved plan), the number of distinct recipes in saved plans, and the number of saved plans whose active targets were all met within 10 %. The user shall be able to turn gamification off without affecting planning or hard constraints.
*Trace:* UC-07 · – (no goal yet, I-10) · MKT
