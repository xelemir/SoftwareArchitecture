# Traceability Matrix – MealSwipe

**Iteration 0:** state of the artifacts on 2026-12-04, without corrections.

**Iteration 1 (requirements only):** the FR rows reflect the revised [functional.md](../requirements/functional.md) (split IDs FR-nn.m, FR-04 retired), and NFR-17 was added to [non-functional.md](../requirements/non-functional.md). All other artifacts and rows are unchanged. See [3.8](#38-status-after-iteration-1-requirements) and the change log.

---

## 1. Traceability model

### 1.1 Entities and identifiers

| Entity | ID scheme | Document of origin |
|---|---|---|
| Stakeholder | Abbreviation (EU, HC, …) | [stakeholders/stakeholder-table.md](../stakeholders/stakeholder-table.md) |
| Goal / quality goal / task | G-nn / QG-nn / T-nn | [models/goal-model.md](../models/goal-model.md) |
| Use case | UC-nn, UC-nn-m (sub use case), UC-nna (extension) | [models/use-case-diagram.md](../models/use-case-diagram.md), [use-cases/](../use-cases/) |
| Functional requirement | FR-nn, FR-nn.m (split requirement) | [requirements/functional.md](../requirements/functional.md) |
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
| G-01 | Meal plan | Goal | User | AND-refines G-02 and T-03 (I-29) |
| G-02 | Shopping list | Goal | User | AND-refines G-03; *helps* QG-03 |
| G-03 | Shopping planning | Goal | User | Root goal |
| G-04 | Sell promoted items | Goal | Supermarket | Receives dependency "Item prices" |
| QG-01 | Easy/Enjoyable meal selection | Quality | User | – |
| QG-02 | Provide varying/healthy meal plan | Quality | MealSwipe | – |
| QG-03 | Reduce meal planning time | Quality | User | – |
| T-01 | Enter preferences | Task | User | *helps* QG-01 |
| T-02 | Create a meal plan | Task | MealSwipe | *makes* QG-02 |
| T-03 | Select meals | Task | User | AND-refined by G-01 (I-29); *hurts* QG-03 |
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
- AND-refinement ancestors are not repeated (G-01 → G-02 → G-03).

| Req | G-01 | G-02 | G-03 | G-04 | QG-01 | QG-02 | QG-03 | T-01 | T-02 | T-03 | T-04 | UC-01 | UC-02 | UC-02-1 | UC-02-2 | UC-03 | UC-04 | UC-04-1 | UC-04-2 | UC-04-3 | UC-04-4 | UC-05 | UC-06 | UC-07 | Goal? | UC? | Stakeholders | Issues |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **FR-01.1** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG | I-10, I-33, I-34 |
| **FR-01.2** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG | I-10, I-33 |
| **FR-01.3** |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ~ | EU, REG | I-10, I-15, I-33 |
| **FR-01.4** |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ~ | EU, HC, DR, REG | I-10, I-33 |
| **FR-01.5** |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ~ | REG | I-10, I-20 |
| **FR-02.1** |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | DR | I-23, I-34 |
| **FR-02.2** |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  | ✓ | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ | HC | I-23 |
| **FR-03** | ✓ |  |  |  |  |  |  | ✓ |  |  |  |  | ~ | ~ |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, HC, BC | I-01, I-14, I-23, I-24 |
| **FR-04** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | – | – | – | retired, merged into FR-03 (I-01) |
| **FR-05.1** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ~ | EXT, DEV | I-10, I-21, I-26, I-33 |
| **FR-05.2** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ~ | EXT, BC | I-10, I-26, I-33 |
| **FR-06** |  |  |  |  |  |  |  | ~ |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  | ~ | ✓ | DR | I-11, I-23 |
| **FR-07.1** |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  | ✓ |  |  | ✓ | ✓ | EU, HC, BC, DR, EXT | I-27, I-32, I-33 |
| **FR-07.2** |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-33 |
| **FR-07.3** |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ~ | ✓ | EU | I-05, I-33 |
| **FR-08** |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ✓ | ~ | EU | I-12 |
| **FR-09** |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  | ~ | ✓ | EU, DR | – |
| **FR-10** |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ✓ | EU | I-10 |
| **FR-11** |  |  |  |  | ✓ |  | ✓ | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  | ✓ | ✓ | EU | I-02, I-12, I-21, I-31 |
| **FR-12** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ | HC, NUT | – |
| **FR-13** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ | HC, NUT, EXT | I-05, I-34 |
| **FR-14** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | EU, DEV | I-05, I-10, I-34 |
| **FR-15** | ✓ |  |  |  |  |  |  |  | ✓ | ⚠ |  |  |  |  |  |  |  |  | ~ |  |  | ⚠ |  |  | ✓ | ~ | EU, BC | I-11, I-22, I-34 |
| **FR-16** |  |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ |  | ✓ |  |  |  | ✓ | ✓ | HC, BC, DR | I-03, I-11 |
| **FR-17** | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ✓ | ~ | EU | I-22 |
| **FR-18** | ✓ |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ | EU, HC, BC | I-13, I-22 |
| **FR-19** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ⚠ | HC | I-13 |
| **FR-20** |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-24 |
| **FR-21** |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | BC, EU | I-04, I-11, I-26 |
| **FR-22** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ | ✓ | EU, HC | I-15 |
| **FR-23** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ⚠ | ✓ | EU | I-10 |
| **FR-24** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ | ⚠ | ~ | MKT | I-06, I-10, I-34 |
| **NFR-01** |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-07 |
| **NFR-02** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-07, I-22, I-35 |
| **NFR-03** |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  | ✓ |  |  | ⚠ | ✓ | EU, DEV | I-07, I-10 |
| **NFR-04** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | EU, DEV | I-05, I-10 |
| **NFR-05** |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ | ⚠ | ✓ | EU | I-10 |
| **NFR-06** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | HC, DR, REG | I-05, I-10 |
| **NFR-07** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG, HC, DR | I-10 |
| **NFR-08** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG | I-10, I-36 |
| **NFR-09** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  | ⚠ | ✓ | DEV, PM | I-08, I-10 |
| **NFR-10** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  | ⚠ | ~ | DEV, EXT | I-08, I-10 |
| **NFR-11** |  |  |  |  | ✓ |  | ✓ |  |  |  |  | ✓ |  |  |  |  | ✓ |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | – |
| **NFR-12** |  |  |  |  | ✓ |  |  |  |  |  |  | ✓ | ✓ |  |  |  | ~ |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ | EU | I-09, I-25 |
| **NFR-13** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  | ✓ | ✓ | HC, BC, NUT | – |
| **NFR-14** |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  | ⚠ | ✓ | DR | I-11 |
| **NFR-15** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ⚠ | DEV, PM | I-10 |
| **NFR-16** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ⚠ | ~ | EXT | I-10, I-21, I-36 |
| **NFR-17** |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ⚠ | ✓ | EU, REG | I-10, I-36 |
| **Σ traces** | **4** | **2** | 0 (via G-02) | ⚠ 0 | **9** | **7** | **5** | **6** | **2** | ⚠ 0 | **2** | **10** | **8** | **5** | **1** | **1** | **14** | **4** | **3** | **9** | **2** | **8** | **7** | **4** |  |  |  |  |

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
| I-22 | User picks the meals vs. system generates X meals | UC-05, T-03 ↔ FR-15 – 18 | 6, 7 | Team decision, then align |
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

### 3.8 Status after iteration 1 (requirements)

Only `functional.md` and `non-functional.md` were changed. Issues that need changes in other artifacts stay open for their owners.

| ID | Status | Change in functional.md |
|---|---|---|
| I-01 | Resolved | FR-04 merged into FR-03 (ID retired). |
| I-02 | Resolved | FR-11 keeps only the observable yes/no behaviour. |
| I-03 | Not applied, to discuss | Without the order and tie-break, FR-16 is ambiguous and not verifiable (Task 7). |
| I-04 | Not applied, to discuss | NFR-13 ("exact to EUR 0.01") needs the fixed rounding rule in FR-21. |
| I-05, I-06 | Not applied, to discuss | LLM evaluator and gamification are planned PIBA extensions (weeks 8–10); kept as *Extension*. FR-24 now names concrete measures. |
| I-15 | Partly resolved | Sign-out kept as FR-01.3 (needed for NFR-07 on shared devices). Use case for logout and saving a plan still missing (Task 6). |
| I-20 | Resolved in FRs | FR-01.5 added. A use case for deleting the account is still missing (Task 6). |
| I-22 | Open | FR-15 unchanged (system generates the plan, as in the PIBA). Team decision needed, then UC-05 to be aligned (Task 6). |
| I-23 | Resolved in FRs | FR-02.1 now includes excluded ingredients and the diet type, as in UC-02-1. FR-02.2 adds a profile default cooking-time maximum that FR-03 can override per plan. Fixed allergen set (EU 1169/2011) instead of free allergen entry. |
| I-24 | Open | FR-03 keeps servings per plan. UC-05 still takes them from the profile (Task 6). |
| I-07 | Not applied, to discuss | Task 8 requires an operating context for every NFR. NFR-02 and NFR-03 already reuse the NFR-01 environment instead of repeating it. |
| I-08 | Resolved | NFR-09/10: primary criterion is the set of changed files; "familiar developer" replaced by "a team member who did not implement the existing evaluator/adapter, working only from the documented interface". |
| I-09 | Not applied, to discuss | Browsers and viewport widths are the operating context of NFR-12 (Task 8). |
| I-28 | Resolved in NFRs | non-functional.md now uses ISO/IEC 25010:2023, as in the sources table (usability → interaction capability, portability → flexibility, safety added). |
| I-27 | Partly resolved | Terms table added to functional.md; FRs use *recipe*, *dish card*, *meal*, *coarse question*, *dietary exclusions*, *hard constraints*. Other artifacts unchanged. |

**New issues raised in iteration 1:**

| ID | Issue | Where | Task | Status |
|---|---|---|---|---|
| I-31 | Coarse questions are Core in FR-11 but scheduled as an extension in the PIBA (weeks 8–10) | FR-11 ↔ PIBA | 7 | Kept Core, to discuss: UC-04 and NFR-11/12 rely on the questions. |
| I-32 | Allergens were not shown on recipes, although users with dietary restrictions need them (EU 1169/2011) | FR-07 | 7 | Resolved: FR-07.1. |
| I-33 | Compound requirements are hard to trace and verify | FR-01, FR-05, FR-07 | 7 | Resolved: split into FR-01.1 – 01.5, FR-05.1 – 05.2, FR-07.1 – 07.3. |
| I-35 | NFR-02 tested only 1–7 meals and 1–4 servings although FR-03 allows 1–14 and 1–10; "feasible request" undefined (V&V report) | NFR-02 ↔ FR-03 | 8 | Resolved: full FR-03 range, *feasible* defined. |
| I-36 | No ISO sub-characteristics; NFR-16 is a legal constraint rather than compatibility; no NFR for password storage and sessions although FR-01.1 – 01.3 introduce them | NFRs | 8 | Resolved: sub-characteristic per NFR, NFR-16 marked as constraint, NFR-17 added; NFR-14 now classified as safety. |
| I-34 | Undefined terms: "unique credentials", "supported allergen set", source of a failed evaluation, "preference pool", "personalized explanation", "such as" (partly from the V&V report) | FR-01, 02, 13, 14, 15, 24 | 7 | Resolved. |

---


## 4. Change log

| Iteration | Date | Change request | Change and reason | Artifacts changed | Responsible | Status |
|---|---|---|---|---|---|---|
| 0 | 2026-12-04 | – | Traceability model defined. Baseline traces of the existing artifacts recorded, and 30 change requests raised. | traceability-matrix.md | Task 10 | Closed |
| 1 | 2026-12-04 | I-01 – I-09, I-15, I-20, I-22 – I-24, I-27, I-28, I-31 – I-36 | Functional requirements revised: compound FRs split, FR-04 merged into FR-03, terms defined, account deletion and allergen display added, traces added to every FR. Non-functional requirements aligned with ISO/IEC 25010:2023 and tagged with sub-characteristics; NFR-02 range and *feasible* defined; NFR-09/10 made verifiable; NFR-16 marked as constraint; NFR-17 (credentials and sessions) added. Other artifacts unchanged. | functional.md, non-functional.md, traceability-matrix.md (requirement rows, 3.8) | Tasks 7, 8 | Closed |
