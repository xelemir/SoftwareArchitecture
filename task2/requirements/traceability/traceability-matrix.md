# Traceability Matrix – MealSwipe

**Iterations:** iteration 0 recorded the traces of the first artifact versions (2026-12-04) and raised change requests I-01 – I-30. Iteration 1 revised the functional and non-functional requirements (I-31 – I-36). Iteration 2 aligned all models with the requirements (2026-12-07). Sections 1 and 2 show the current state; section 3 summarizes all change requests and their resolution. All IDs in this document are the current IDs.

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

IDs as defined in [goal-model.md](../models/goal-model.md) (I-29).

| ID | Element | Type | Actor | Refinement / contribution in model |
|---|---|---|---|---|
| G-01 | Meal plan | Goal | User | AND-refines G-02; AND-refined by T-03 |
| G-02 | Shopping list | Goal | User | AND-refines G-03; *helps* QG-03 |
| G-03 | Shopping planning | Goal | User | Root goal |
| G-04 | Provide recipe data | Goal | Recipe catalog | Dependee of "Ingredients/Preparation" (T-02) |
| G-05 | User accounts | Goal | MealSwipe | Depends on T-05 for "User data" |
| QG-01 | Easy/Enjoyable meal selection | Quality | User | – |
| QG-02 | Provide varying/healthy meal plan | Quality | MealSwipe | – |
| QG-03 | Reduce meal planning time | Quality | User | – |
| QG-04 | Respect dietary restrictions | Quality | MealSwipe | – |
| QG-05 | Stay within budget | Quality | MealSwipe | – |
| T-01 | Enter preferences | Task | User | *helps* QG-01 |
| T-02 | Create a meal plan | Task | MealSwipe | *makes* QG-02 and QG-04; depends on G-04 for "Ingredients/Preparation" |
| T-03 | Select meals (by liking recipes) | Task | User | AND-refines G-01; *hurts* QG-03 |
| T-04 | Create a shopping list | Task | MealSwipe | *helps* QG-05 |
| T-05 | Register/Login | Task | User | Dependee of "User data" (G-05) |

### 1.4 Use cases

| ID | Use case | Spec |
|---|---|---|
| UC-01 / 01a / 01b / 01c | Authorize / Login / Register new account / Logout | – |
| UC-02 | Update user profile | – |
| UC-02-1 | Set hard filters (dietary, cooking time, ...) | [Spec 3](../use-cases/use-case-specification-3.md) |
| UC-02-2 | Set profile defaults | – |
| UC-03 | Start new meal planning | – |
| UC-04 | Enter meal preferences | [Spec 1](../use-cases/use-case-specification-1.md) |
| UC-04-1 | Find matching recipes | – |
| UC-04-2 | Evaluate recipe health against targets | – |
| UC-05 | Generate meal plan | [Spec 2](../use-cases/use-case-specification-2.md) |
| UC-05-1 | Rank meal plans | – |
| UC-05-2 | Ensure varying meal plan | – |
| UC-06 | View shopping list | – |
| UC-07 | View past planning/stats | – |
| UC-08 | Delete account | – |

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

State after iteration 2.

| Mark | Meaning |
|---|---|
| ✓ | trace exists |
| ~ | weak or partial trace |
| – in `Goal?` (FR) | no matching goal; the FR traces to a use case (Task 7 requires goals *or* use cases) |
| S in `Goal?` (NFR) | justified by stakeholder concerns only (relationship *justified by*, 1.2) |
| ⚠ 0 in `Σ traces` | the goal / use case is not realized by any requirement |
| empty | no relationship (normal) |

- The UC-01 column includes UC-01a, UC-01b, and UC-01c.
- AND-refinement ancestors are not repeated (T-03 → G-01 → G-02 → G-03).

| Req | G-01 | G-02 | G-03 | G-04 | G-05 | QG-01 | QG-02 | QG-03 | QG-04 | QG-05 | T-01 | T-02 | T-03 | T-04 | T-05 | UC-01 | UC-02 | UC-02-1 | UC-02-2 | UC-03 | UC-04 | UC-04-1 | UC-04-2 | UC-05 | UC-05-1 | UC-05-2 | UC-06 | UC-07 | UC-08 | Goal? | UC? | Stakeholders | Related issues (closed) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **FR-01.1** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, REG | I-10, I-33, I-34 |
| **FR-01.2** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, REG | I-10, I-33 |
| **FR-01.3** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, REG | I-10, I-15, I-33 |
| **FR-01.4** |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  | ~ | ~ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ~ | EU, HC, DR, REG | I-10, I-33 |
| **FR-01.5** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | ✓ | REG | I-10, I-20 |
| **FR-02.1** |  |  |  |  | ~ |  |  |  | ✓ |  | ✓ |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | DR | I-23, I-34 |
| **FR-02.2** |  |  |  |  | ~ |  | ✓ |  |  |  | ✓ |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | HC | I-23 |
| **FR-03** | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, HC, BC | I-01, I-14, I-23, I-24 |
| **FR-04.1** |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  | ~ |  |  |  |  |  | ✓ | ~ | EXT, DEV | I-10, I-21, I-26, I-33 |
| **FR-04.2** |  |  |  | ✓ |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  | ✓ | ~ | EXT, BC | I-10, I-26, I-33 |
| **FR-05** |  |  |  |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | DR | I-11, I-23 |
| **FR-06.1** |  |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  | ✓ | ✓ | EU, HC, BC, DR, EXT | I-27, I-32, I-33 |
| **FR-06.2** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-33 |
| **FR-06.3** |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | ✓ | ✓ | EU | I-05, I-33 |
| **FR-07** |  |  |  |  |  | ✓ |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-12 |
| **FR-08** |  |  |  |  |  | ~ |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, DR | – |
| **FR-09** |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-10 |
| **FR-10** |  |  |  |  |  | ✓ |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-02, I-12, I-21, I-31 |
| **FR-11** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | ✓ | ✓ | HC, NUT | – |
| **FR-12** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | ✓ | ✓ | HC, NUT, EXT | I-05, I-34 |
| **FR-13** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | – | ✓ | EU, DEV | I-05, I-10, I-34 |
| **FR-14** | ✓ |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  | ✓ | ✓ | EU, BC, DR | I-11, I-22, I-34 |
| **FR-15** |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  | ✓ | ✓ | HC, BC, DR | I-03, I-11 |
| **FR-16** | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  | ✓ | ✓ | EU | I-22 |
| **FR-17** | ✓ |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  | ✓ | ✓ | EU, HC, BC | I-13, I-22 |
| **FR-18** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  | ✓ | ✓ | HC | I-13 |
| **FR-19** |  | ✓ |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  |  | ✓ | ✓ | EU | I-24 |
| **FR-20** |  | ✓ |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ |  |  | ✓ |  |  | ✓ | ✓ | BC, EU | I-04, I-11, I-26 |
| **FR-21** |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  | ✓ |  | ✓ |  | ✓ | ✓ | EU, HC | I-15 |
| **FR-22** | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  | ✓ | ✓ | EU | I-10 |
| **FR-23** |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  | ✓ | ~ | MKT | I-06, I-10, I-34 |
| **NFR-01** |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ | ✓ | EU | I-07 |
| **NFR-02** |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | ✓ |  |  | ✓ | ✓ | EU | I-07, I-22, I-35 |
| **NFR-03** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  | S | ✓ | EU, DEV | I-07, I-10 |
| **NFR-04** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | S | ✓ | EU, DEV | I-05, I-10 |
| **NFR-05** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  | S | ✓ | EU | I-10 |
| **NFR-06** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | S | ✓ | HC, DR, REG | I-05, I-10 |
| **NFR-07** |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, REG, HC, DR | I-10 |
| **NFR-08** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | S | ✓ | EU, REG | I-10, I-36 |
| **NFR-09** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  | S | ✓ | DEV, PM | I-08, I-10 |
| **NFR-10** |  |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  | ✓ | ~ | DEV, EXT | I-08, I-10 |
| **NFR-11** |  |  |  |  |  | ✓ |  | ✓ |  |  |  |  |  |  |  | ✓ |  |  |  |  | ✓ |  |  | ✓ |  |  | ✓ |  |  | ✓ | ✓ | EU | – |
| **NFR-12** |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  | ✓ |  |  | ✓ |  |  | ✓ |  |  | ✓ | ✓ | EU | I-09, I-25 |
| **NFR-13** |  |  |  |  |  |  | ✓ |  |  | ✓ |  |  |  |  |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  | ✓ | ✓ | HC, BC, NUT | – |
| **NFR-14** |  |  |  |  |  |  |  |  | ✓ |  |  |  |  |  |  |  |  | ✓ |  |  |  | ✓ |  |  |  |  |  |  |  | ✓ | ✓ | DR | I-11 |
| **NFR-15** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | S | – | DEV, PM | I-10 |
| **NFR-16** |  |  |  | ~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ~ |  |  |  |  |  |  |  |  | ✓ | ~ | EXT | I-10, I-21, I-36 |
| **NFR-17** |  |  |  |  | ~ |  |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |  |  |  | ✓ | ✓ | EU, REG | I-10, I-36 |
| **Σ traces** | **5** | **2** | 0 (via G-02) | **4** | **5** | **10** | **7** | **5** | **6** | **5** | **7** | **2** | **2** | **2** | **6** | **10** | **6** | **3** | **2** | **1** | **12** | **4** | **9** | **13** | **3** | **2** | **7** | **4** | **1** |  |  |  |  |

---

## 3. Change requests

All change requests are closed.

| ID | Change request | Resolution | Iteration |
|---|---|---|---|
| I-01 | Input validation was a separate, overly technical requirement. | Merged into FR-03. | 1 |
| I-02 | FR-10 prescribed the filter algorithm of the coarse questions. | FR-10 keeps only the observable yes/no behaviour. | 1 |
| I-03 | Proposal: shorten the plan ranking of FR-15. | Rejected: the order and tie-break make FR-15 verifiable. | 2 |
| I-04 | Proposal: drop the rounding rule and price snapshot of FR-20. | Rejected: NFR-13 depends on them. | 2 |
| I-05 | The optional LLM extension needs four requirements (FR-12, FR-13, NFR-04, NFR-06). | Kept as *Extension* (PIBA weeks 8–10). | 2 |
| I-06 | Gamification (FR-23) serves only a marketing concern. | Kept as *Extension*; measures defined. | 1 |
| I-07 | NFR-01 – NFR-03 describe a full test environment. | Rejected: Task 8 requires an operating context; NFR-02 and NFR-03 reuse the NFR-01 environment. | 2 |
| I-08 | "Familiar developer within 8 h" (NFR-09, NFR-10) is not verifiable. | Changed-files criterion; developer defined. | 1 |
| I-09 | NFR-12 names browser versions and viewport widths. | Rejected: these form the operating context of NFR-12. | 2 |
| I-10 | Many requirements had no goal. | Every FR traces to a use case (Task 7: goals *or* use cases); NFRs without a goal are justified by stakeholders (1.2). New goal traces for FR-04.1, FR-04.2, FR-09, FR-22, FR-23. | 2 |
| I-11 | No goal for dietary safety and budget. | QG-04 *Respect dietary restrictions* and QG-05 *Stay within budget* added. | 2 |
| I-12 | UC-04 had no like/dislike and no answer revision. | UC-04 steps 6–7 and alternative 4a. | 2 |
| I-13 | No use case showed the plan summary (FR-17, FR-18). | UC-05 step 3. | 2 |
| I-14 | The planning inputs were in no use case. | UC-03 and UC-04 step 1. | 2 |
| I-15 | Saving a plan and signing out were in no use case. | UC-05 step 5; UC-01c *Logout*. | 2 |
| I-16 | The use case specifications had no pre- and postconditions. | Added to all three specifications. | 2 |
| I-17 | The Supermarket goal *Sell promoted items* had no requirement. | Goal removed (out of scope). | 2 |
| I-18 | Cooking methods (UC-02-1) had no requirement. | Removed from UC-02-1 (no catalog data, out of scope). | 2 |
| I-19 | Ingredients in stock (UC-05) had no requirement. | Removed from UC-05 (out of scope). | 2 |
| I-20 | No account deletion (GDPR Art. 17). | FR-01.5 and UC-08 *Delete account*. | 2 |
| I-21 | The domain model missed account, coarse questions, saved plans, and other concepts. | Concepts added to the domain model. | 2 |
| I-22 | The user picked the meals (UC-05, T-03), but the FRs and the PIBA let the system generate the plan. | The system generates the plan from the liked recipes. UC-05 is *Generate meal plan*; T-03 *Select meals* means liking recipes; ranking is in UC-05-1 and UC-05-2. | 2 |
| I-23 | Cooking time and ingredient exclusions were in the profile (UC-02-1) but per plan in the FRs. | Dietary exclusions in the profile (FR-02.1, UC-02-1); profile default for the cooking time, overridable per plan (FR-02.2, FR-03, UC-02-2). | 2 |
| I-24 | UC-05 took the servings from the profile, FR-03 per plan. | UC-05 uses the planning inputs. | 2 |
| I-25 | UC-04 offered buttons only on desktop, contrary to NFR-12. | Buttons on all devices. | 2 |
| I-26 | Prices came from a Supermarket API, the catalog, or a `Retailer`. | Catalog prices only: *Recipe catalog* actor in both models, `Retailer` removed. | 2 |
| I-27 | Different terms for the same concept (recipe/dish/meal, hard filters/dietary exclusions). | Terms of functional.md used in all artifacts. | 2 |
| I-28 | The NFRs used ISO/IEC 25010:2011, the sources the 2023 edition. | ISO/IEC 25010:2023 used. | 1 |
| I-29 | Goal model without IDs, with a typo and a reversed refinement link. | IDs listed, typo and link fixed. | 2 |
| I-30 | The V&V report listed the goal model and use case diagram as missing. | V&V iterations 2 and 3 check both models. | 2 |
| I-31 | Coarse questions are *Core* in FR-10 but an extension in the PIBA schedule. | Kept *Core*: UC-04 depends on them. | 2 |
| I-32 | Recipes did not show allergens (EU 1169/2011). | FR-06.1 shows the declared allergens. | 1 |
| I-33 | Compound requirements were hard to trace and verify. | Split into FR-01.1 – FR-01.5, FR-04.1 – FR-04.2, FR-06.1 – FR-06.3. | 1 |
| I-34 | Undefined terms (credentials, allergen set, evaluation source, and others). | Terms table in functional.md; terms defined in the FRs. | 1 |
| I-35 | NFR-02 covered only part of the FR-03 input range; "feasible" was undefined. | Full range; *feasible* defined. | 1 |
| I-36 | NFRs lacked sub-characteristics; NFR-16 was classified as compatibility; no NFR for credentials and sessions. | Sub-characteristic per NFR; NFR-16 is a constraint; NFR-17 added. | 1 |

---

## 4. Change log

| Iteration | Date | Change requests | Change and reason | Artifacts changed | Responsible | Status |
|---|---|---|---|---|---|---|
| 0 | 2026-12-04 | – | Traceability model defined; baseline traces of the first artifact versions recorded; change requests I-01 – I-30 raised. | traceability-matrix.md | Task 10 | Closed |
| 1 | 2026-12-04 | I-01, I-02, I-06, I-08, I-28, I-32 – I-36 | Functional requirements revised: compound FRs split, input validation merged into FR-03, terms defined, account deletion and allergen display added, traces added. Non-functional requirements aligned with ISO/IEC 25010:2023 and tagged with sub-characteristics; NFR-02 range and *feasible* defined; NFR-09/10 made verifiable; NFR-16 marked as constraint; NFR-17 added. | functional.md, non-functional.md, traceability-matrix.md | Tasks 7, 8 | Closed |
| 2 | 2026-12-07 | I-03 – I-05, I-07, I-09 – I-27, I-29 – I-31 | Models aligned with the requirements: the system generates the plan (I-22); goals QG-04, QG-05, and G-04 *Share recipe data* added, *Sell promoted items* removed; use cases extended (UC-01c, UC-08, UC-05-1, UC-05-2) and specified with pre- and postconditions; price source unified; IDs renumbered without gaps; traces recomputed. | goal-model.md, goalModel.svg, use-case-diagram.md, use-case-specification-1–3.md, domain-model.md, functional.md, traceability-matrix.md, verification-validation-report.md | Tasks 4–7, 9, 10 | Closed |
| 3 | 2026-12-09 | I-10, I-20 | Account goals added to the goal model: G-05 *User accounts* and T-05 *Register/Login* now trace the account requirements (FR-01.1 – FR-02.2, NFR-07, NFR-17). *Delete account* became a separate use case (UC-08). G-04 renamed *Provide recipe data* and linked to T-02. Pre- and postconditions of the use case specifications rewritten as lists. Tables 1.3 and 1.4 and Σ recomputed. | goal-model.md, goalModel.svg, use-case-diagram.md, use-case-specification-1–3.md, functional.md, non-functional.md, traceability-matrix.md, requirements-specification.pdf | Tasks 5, 6, 10, 11 | Closed |
