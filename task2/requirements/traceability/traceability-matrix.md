# Traceability Matrix – MealSwipe

**Iteration 0:** state of the artifacts on 2026-12-04, without corrections.

---

## 1. Traceability model

### 1.1 Entities and identifiers

| Entity | ID scheme | Document of origin |
|---|---|---|
| Stakeholder | Abbreviation (EU, HC, …) | [stakeholders/stakeholder-table.md](../stakeholders/stakeholder-table.md) |
| Goal / quality goal / task | G-nn / QG-nn / T-nn | [models/goal-model.md](../models/goal-model.md) |
| Use case | UC-nn, UC-nn-m (sub use case), UC-nna (extension) | [models/use-case-diagram.md](../models/use-case-diagram.md), [use-cases/](../use-cases/) |
| Functional requirement | FR-nn | [requirements/functional.md](../requirements/functional.md) |
| Non-functional requirement | NFR-nn | [requirements/non-functional.md](../requirements/non-functional.md) |
| Change request / issue | I-nn | This document |

### 1.2 Relationship types

| Relationship | From → To | Meaning |
|---|---|---|
| *concerns* | Goal → Stakeholder | The goal addresses a concern of the stakeholder. |
| *realizes* | Use case → Goal | The interaction contributes to fulfilling the goal. |
| *derived from* | FR → Use case / Goal | The requirement was derived from the use case scenario or the goal. |
| *justified by* | NFR → Quality goal / Stakeholder | The quality requirement makes a quality goal or stakeholder concern measurable. |
| *conflicts with* | any → any | The two artifacts state incompatible things. Every conflict becomes a change request (I-nn). |

**Directions:** backward = row (requirement → origin), forward = column (goal/use case → requirements).

### 1.3 Goal model elements

Provisional IDs (I-29).

| ID | Element (as named in goal model) | Type | Actor | Refinement / contribution in model |
|---|---|---|---|---|
| G-01 | Shopping planning | Goal | User | Root goal |
| G-02 | Shopping list | Goal | User | AND-refines G-01; *helps* QG-02 |
| G-03 | Meal plan | Goal | User | AND-refines G-02 and T-02 (I-29) |
| G-04 | Sell promoted items | Goal | Supermarket | Receives dependency "Item prices" |
| QG-01 | Easy/Enjoyable meal selection | Quality | User | – |
| QG-02 | Reduce meal planning time | Quality | User | – |
| QG-03 | Provide varying/healthy meal plan | Quality | MealSwipe | – |
| T-01 | Enter preferences | Task | User | *helps* QG-01 |
| T-02 | Select meals | Task | User | AND-refined by G-03 (I-29); *hurts* QG-02 |
| T-03 | Create a meal plan | Task | MealSwipe | *makes* QG-03 |
| T-04 | Create a shopping list | Task | MealSwipe | Depends on Supermarket for "Item prices" |

### 1.4 Use cases

| ID | Use case | Spec |
|---|---|---|
| UC-01 / 01a / 01b | Authorize / Login / Register new account | – |
| UC-02 | Update user profile | – |
| UC-02-1 | Set hard filter values | [Spec 3](../use-cases/use-case-specification-3.md) |
| UC-02-2 | Set user data | – |
| UC-03 | Start new meal planning | – |
| UC-04 | Enter meal preferences | [Spec 1](../use-cases/use-case-specification-1.md) |
| UC-04-1 | Find matching meals | – |
| UC-04-2 | Rank meals | – |
| UC-04-3 | Evaluate recipe health against diet | – |
| UC-04-4 | Ensure varying meal plan | – |
| UC-05 | Select actual meal(s) to shop for | [Spec 2](../use-cases/use-case-specification-2.md) |
| UC-06 | View shopping list | – |
| UC-07 | View past planning/stats | – |

### 1.5 Stakeholders

| Abbr. | Stakeholder | Abbr. | Stakeholder |
|---|---|---|---|
| EU | End users | DEV | Software developers |
| HC | Health-conscious users | EXT | External service providers |
| DR | Users with dietary restrictions | MKT | Marketing |
| BC | Budget-conscious users | REG | Regulatory authorities |
| PM | Project manager | NUT | Nutrition experts |

---

## 2. Traceability matrix (vertical, forward and backward)

| Mark | Meaning |
|---|---|
| ✓ | trace exists |
| ~ | weak or partial trace |
| ⚠ in a goal/UC cell | conflicting trace (the artifacts contradict each other) |
| ⚠ in `Goal?` / `UC?` | the requirement has no trace to any goal / use case |
| ⚠ 0 in `Σ traces` | the goal / use case is not realized by any requirement |
| empty | no relationship (normal) |

- The UC-01 column includes UC-01a and UC-01b.
- AND-refinement ancestors are not repeated (G-03 → G-02 → G-01).

| Req | G-01 | G-02 | G-03 | G-04 | QG-01 | QG-02 | QG-03 | T-01 | T-02 | T-03 | T-04 | UC-01 | UC-02 | UC-02-1 | UC-02-2 | UC-03 | UC-04 | UC-04-1 | UC-04-2 | UC-04-3 | UC-04-4 | UC-05 | UC-06 | UC-07 | Goal? | UC? | Stakeholders | Issues |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **FR-01** |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ~ | EU, REG | I-10, I-15 |
| **FR-02** |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  | ✓ | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ | HC, DR | I-23 |
| **FR-03** |  |  | ✓ |  |  |  |  | ✓ |  |  |  |  |  | ~ |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, HC, BC | I-14, I-23, I-24 |
| **FR-04** |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  | ~ |  |  |  |  |  |  |  |  | ⚠ | ~ | EU | I-01, I-10 |
| **FR-05** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ~ | EXT, DEV | I-10, I-21, I-26 |
| **FR-06** |  |  |  |  |  |  |  | ~ |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  | ~ | ✓ | DR | I-11, I-23 |
| **FR-07** |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  | ✓ |  |  | ✓ | ✓ | EU, HC, BC, EXT | I-27 |
| **FR-08** |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ✓ | ~ | EU | I-12 |
| **FR-09** |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  | ~ | ✓ | EU, DR | – |
| **FR-10** |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ✓ | EU | I-10 |
| **FR-11** |  |  |  |  | ✓ | ✓ |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  | ✓ | ✓ | EU | I-02, I-12, I-21 |
| **FR-12** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ | HC, NUT | – |
| **FR-13** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ | HC, NUT, EXT | I-05 |
| **FR-14** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | EU, DEV | I-05, I-10 |
| **FR-15** |  |  | ✓ |  |  |  |  |  | ⚠ | ✓ |  |  |  |  |  |  |  |  | ~ |  |  | ⚠ |  |  | ✓ | ~ | EU, BC | I-11, I-22 |
| **FR-16** |  |  |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  | ✓ |  |  |  | ✓ | ✓ | HC, BC, DR | I-03, I-11 |
| **FR-17** |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ✓ | ~ | EU | I-22 |
| **FR-18** |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ | EU, HC, BC | I-13, I-22 |
| **FR-19** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ⚠ | HC | I-13 |
| **FR-20** |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-24 |
| **FR-21** |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | BC, EU | I-04, I-11, I-26 |
| **FR-22** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ | ✓ | EU, HC | I-15 |
| **FR-23** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ⚠ | ✓ | EU | I-10 |
| **FR-24** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ | ⚠ | ~ | MKT | I-06, I-10 |
| **NFR-01** |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-07 |
| **NFR-02** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-07, I-22 |
| **NFR-03** |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  | ✓ |  |  | ⚠ | ✓ | EU, DEV | I-07, I-10 |
| **NFR-04** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | EU, DEV | I-05, I-10 |
| **NFR-05** |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ | ⚠ | ✓ | EU | I-10 |
| **NFR-06** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | HC, DR, REG | I-05, I-10 |
| **NFR-07** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG, HC, DR | I-10 |
| **NFR-08** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG | I-10 |
| **NFR-09** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | DEV, PM | I-08, I-10 |
| **NFR-10** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  | ⚠ | ~ | DEV, EXT | I-08, I-10 |
| **NFR-11** |  |  |  |  | ✓ | ✓ |  |  |  |  |  | ✓ |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | – |
| **NFR-12** |  |  |  |  | ✓ |  |  |  |  |  |  | ✓ | ✓ |  |  |  | ~ |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-09, I-25 |
| **NFR-13** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  | ✓ | ✓ | HC, BC, NUT | – |
| **NFR-14** |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  | ⚠ | ✓ | DR | I-11 |
| **NFR-15** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ⚠ | DEV, PM | I-10 |
| **NFR-16** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ~ | EXT | I-10, I-21 |
| **Σ traces** | 0 (via G-02) | **2** | **4** | ⚠ 0 | **7** | **5** | **7** | **5** | ⚠ 0 | **2** | **2** | **6** | **6** | **4** | **1** | **2** | **12** | **4** | **3** | **8** | **2** | **8** | **7** | **4** |  |  |  |  |

## 3. Open issues

### 3.1 Too detailed or possibly unneeded requirements

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-01 | Technical input checks ("non-finite" etc.) | FR-04 | 7 | Shorten, or merge into FR-03 |
| I-02 | Prescribes the filter algorithm | FR-11 | 7 | Keep only "questions narrow the candidates" |
| I-03 | 4-level ranking order and a tie-break by recipe IDs | FR-16 | 7 | "Rank by nutrient fit, cost, variety" |
| I-04 | Half-up rounding and price snapshot | FR-21 | 7 | "Show estimated total, mark missing prices" |
| I-05 | Optional LLM extension takes 4 requirements | FR-13, FR-14, NFR-04, NFR-06 | 7, 8 | Decide if planned, else remove or defer |
| I-06 | Optional gamification, only a Marketing concern | FR-24 | 7 | Decide if planned, else remove or defer |
| I-07 | Full test environment and load mix | NFR-01, NFR-02, NFR-03 | 8 | One target per NFR, setup to the test plan |
| I-08 | "Familiar developer within 8 h" is not verifiable | NFR-09, NFR-10 | 8 | "Change only touches the adapter" |
| I-09 | Browser versions and viewport widths | NFR-12 | 8 | "Every action works without swiping" |

### 3.2 Missing goals

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-10 | No goal for authentication, validation, catalog import, AI fallback, reopening plans, gamification, reliability, security, maintainability, portability | FR-01, 04, 05, 10, 14, 23, 24; NFR-03 – 10, 15, 16 | 5 | Resolve 3.1 first, then add PIBA quality goals |
| I-11 | No goal for dietary safety and budget | FR-06, 15, 16, 21; NFR-14 | 5 | Add *Respect dietary restrictions*, *Stay within budget* |

### 3.3 Missing use cases or use-case steps

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-12 | No dish like/dislike, no answer revision | UC-04 ↔ FR-08, FR-11 | 6 | Add the steps to UC-04 |
| I-13 | No use case shows the plan summary | FR-18, FR-19 | 6 | Add a step to UC-05 |
| I-14 | Planning inputs (X, servings, budget) are in no use case | FR-03, UC-03 | 6 | Add the steps to UC-03 or UC-04 |
| I-15 | Saving a plan and signing out are in no use case | FR-22, FR-01 | 6 | Add "save plan"; drop sign-out from FR-01 |
| I-16 | No preconditions or postconditions | UC specs 1–3 | 6 | Add both to each spec |

### 3.4 Missing requirements

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-17 | Goal *Sell promoted items* has no requirement | Goal model G-04 | 5 | Remove the goal |
| I-18 | Cooking methods/devices have no requirement | UC-02-1 step 5 | 6, 7 | Remove from UC, or add an FR |
| I-19 | Ingredients in stock have no requirement | UC-05 alt. 2a | 6, 7 | Remove from UC, or add an FR |
| I-20 | No account/data deletion (GDPR) | Sources, FR-01, FR-02 | 7 | Add an FR |

### 3.5 Missing domain concepts

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-21 | Missing: user account, coarse question/answer, recipe preference tags, saved plan, plan nutrient targets, cooking-time max, attribution, evaluation source, gamification progress | Domain model ↔ FR-01, 03, 05, 08, 11, 12 – 14, 21 – 24 | 4 | Resolve 3.1 first, then add what remains |

### 3.6 Artifacts not correlating

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-22 | User picks the meals vs. system generates X meals | UC-05, T-02 ↔ FR-15 – 18 | 6, 7 | Team decision, then align |
| I-23 | Cooking time in the profile vs. per plan; free ingredient exclusions vs. fixed diet set | UC-02-1 ↔ FR-02, FR-03 | 6, 7 | Decide and align |
| I-24 | Servings from the profile vs. per plan | UC-05 ↔ FR-03 | 6 | Use the per-plan value in UC-05 |
| I-25 | Buttons only on desktop vs. everywhere | UC-04 ↔ NFR-12 | 6 | Buttons on all platforms |
| I-26 | Price source: Supermarket API vs. catalog vs. `Retailer` | UC diagram, goal model, FR-05, FR-21, domain model | 4, 5, 6 | Agree on one concept and name |
| I-27 | Different terms: recipe/dish/meal, coarse/categorizing question, exclusions/hard filters, HealthRating/health evaluation | All | 4, all | Fix the terms in the glossary |
| I-28 | ISO/IEC 25010:2023 vs. 2011 | Sources ↔ NFRs | 3, 8 | Use one version |

### 3.7 Other

| ID | Issue | Where | Task | Fix |
|---|---|---|---|---|
| I-29 | No IDs, typo "healty", combined qualities, Meal plan/Select meals link reversed | Goal model | 5 | Add IDs, split the qualities, fix the link |
| I-30 | Goal model and UC diagram still listed as "Missing" | V&V report | 9 | Re-check both models |

---


## 4. Change log

| Iteration | Date | Change request | Change and reason | Artifacts changed | Responsible | Status |
|---|---|---|---|---|---|---|
| 0 | 2026-12-04 | – | Traceability model defined. Baseline traces of the existing artifacts recorded, and 30 change requests raised. | traceability-matrix.md | Task 10 | Closed |
