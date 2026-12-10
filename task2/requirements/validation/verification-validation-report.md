# Validation Report
Every functional and non-functional requirement in [/requirements](./../requirements/) has been checked for completeness, consistency, correctness, and verifiability according to the definitions in the lecture (SA03-RE-Specification).

The models have been checked after; whether those align with the specified requirements.

All requirements for the system originated from within the team itself and were collaboratively developed.
The consulted sources include all team participants.

---
### First Iteration
The first iteration lead to following results:
#### Functional Requirements
- FR-01 lacks further specification about "unique credentials".
- There may be inconsistent naming involving "recipes" and "dishes" (e.g. FR-04 – FR-08).
- **(Extension)** FR-13 may be incomplete and therefore unverifiable in terms of how the source of failure is identified and does not specify the case when discovery/planning is actually not possible.
- Rest passed ✔️

#### Non-functional Requirements
- NFR-02: What is a *feasible* test request?
- Verifiability of NFR-09,10,11 is questionable; what defines a "familiar developer"?
- Rest passed ✔️


#### Domain Model
- User Account Management (Register, Sign In, ...) missing (FR-01)
- Either SwipeSession is missing the coarse-questions or the session has to be split into swipe and coarse-questions.
- System is missing on plan history per user.
- Rest passed ✔️

#### Goal Model
- Missing

#### Use Case Diagram
- Missing

---
### Second Iteration
#### Functional Requirements
- Every problem of first iteration addressed ✔️
- Passed ✔️

#### Non-functional Requirements
- Every problem of first iteration addressed ✔️
- Passed ✔️

#### Domain Model
- Every problem of first iteration addressed ✔️
- Passed ✔️

#### Goal Model
- Consistent with Requirements ✔️

#### Use Case Diagram
- Consistent with Requirements ✔️

---
### Third Iteration
The models were checked again against the requirements, this time row by row with the traceability matrix. Iteration 2 had missed these conflicts and gaps:
- Use case model: UC-05 let the user pick the meals, while FR-14 – FR-17 and the PIBA let the system generate the plan (I-22). Servings came from the profile instead of the planning inputs (I-24). Buttons were offered only on desktop, contrary to NFR-12 (I-25). Steps for like/dislike, plan summary, saving a plan, logout, and account deletion were missing; the specifications had no pre- and postconditions (I-12 – I-16, I-20). Cooking methods and ingredients in stock had no requirement (I-18, I-19).
- Goal model: no goal for dietary safety and budget (I-11); goal *Sell promoted items* had no requirement (I-17); typo and reversed refinement link (I-29).
- Price source: Supermarket (API), catalog prices, and `Retailer` named the same concept differently across the models (I-26).

All points were resolved (traceability matrix, section 3). Result:

#### Functional and Non-functional Requirements
- Traces updated to the revised models; every FR traces to a use case ✔️

#### Domain Model
- `Retailer` removed; prices are catalog prices ✔️

#### Goal Model
- Consistent with Requirements ✔️ (every goal is realized by at least one requirement; G-03 through G-02)
- Account goals G-05 *User accounts* and T-05 *Register/Login* added afterwards (change log, iteration 3); realized by FR-01.1 – FR-02.2, NFR-07, and NFR-17 ✔️

#### Use Case Diagram and Specifications
- Consistent with Requirements ✔️ (every use case is realized by at least one requirement)

---
### Verification against sources
AI-generated content was checked against the following sources:

| Checked content | Source | Result |
|---|---|---|
| 14 allergen groups (FR-02.1, FR-06.1, NFR-14) | EU Regulation 1169/2011, Annex II | Correct: 14 groups ✔️ |
| Right to erasure (FR-01.5) | GDPR, Art. 17 | Correct ✔️ |
| Quality characteristics and sub-characteristics (non-functional.md) | ISO/IEC 25010:2023 | Correct names of the 2023 edition (safety added; interaction capability and flexibility renamed) ✔️ |
| Structure of the SRS and of section 3 by feature | IEEE Std 830-1998, section 5 and Annex A.5 | Correct ✔️ |
| Goal model notation | iStar 2.0 language guide, piStar | Correct elements and links ✔️ |
| Password hashing (NFR-17) | OWASP Password Storage Cheat Sheet | Argon2id and bcrypt are recommended; cost factor 12 is above the recommended minimum ✔️ |
| Swipe response time of 200 ms (NFR-01) | MealSwipe PIBA | Matches the PIBA quality attribute ✔️ |

### Validated information and assumptions
- **Validated:** the facts in the table above, and the consistency of all artifacts with each other (iteration 3, traceability matrix).
- **Not validated with external stakeholders:** no representatives outside the team were consulted. The stakeholder concerns, goals, scenarios, and requirements reflect the team's understanding and are therefore assumptions until a user study validates them (PIBA, weeks 11–12).
- **Assumed:** the numeric thresholds of the NFRs except NFR-01 (team estimates for a lab prototype), and the items below.

---
### Remaining Assumptions
- There exists available interfaces to fetch recipes / catalogs from as described in FR-04.1 and FR-04.2.
- The allergen and diet declarations in the catalog data are correct (NFR-14 relies on declared metadata).
- A dedicated server is available to host the server-side of this application.
- **(Extension)** There is an LLM available which can be used for such evaluations as described in FR-12

