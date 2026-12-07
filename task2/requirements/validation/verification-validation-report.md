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
- There may be inconsistent naming involving "recipes" and "dishes" (E.g. FR-05,06,07,08,09).
- **(Extension)** FR-14 may be incomplete and therefore unverifiable in terms of how the source of failure is identified and does not specify the case when discovery/planning is actually not possible.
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
### Remaining Assumptions
- There exists available interfaces to fetch recipes / catalogs from as described in FR-05.
- A dedicated server is available to host the server-side of this application.
- **(Extension)** There is an LLM available which can be used for such evaluations as described in FR-13

