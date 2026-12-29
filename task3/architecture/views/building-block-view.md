# MealSwipe - Building Block View

Identifiers: CT = Container; BB = Building Block; IF = Interface; E = External Interface; VP = Viewpoint. FR, NFR and UC retain their meanings from Sheet 2.

## 1. Context View

Scope: MealSwipe, a web-based meal planning system. The actors and external systems correspond to the Sheet 2 use case diagram. Catalog prices are imported estimates, not live retail prices. The optional LLM only adds explanations to deterministic health evaluations.

```mermaid
flowchart LR
    U["User<br/>Person"]
    subgraph S["MealSwipe system boundary"]
        MS["MealSwipe<br/>Software system<br/>Recipe discovery, meal planning and shopping lists"]
    end
    R["Recipe catalog source<br/>External system"]
    L["LLM provider<br/>External system, optional"]
    U -->|"Uses IF-01"| MS
    MS -->|"Imports recipes and prices: E-01"| R
    MS -.->|"Requests health explanations: E-02"| L
```

| External element | Interaction with MealSwipe | Technical interface |
|---|---|---|
| User (EU, HC, DR, BC) | Registers, authenticates, manages profile, enters preferences and planning inputs, requests plans and shopping lists, views saved plans and optional progress, deletes account. Receives dish cards, evaluations, estimates and validation messages. | Browser UI, HTML/CSS/JavaScript, HTTP(S) to web application. HTTPS required in public deployment (NFR-08). |
| Recipe catalog source (EXT) | Supplies recipe, ingredient, nutrition, allergen, attribution and unit-price data. The internal catalog validates and normalizes it. | Catalog adapter contract; local fixture/file for offline core, optional external HTTPS API. |
| LLM provider (EXT; Extension) | Receives fixed prompt and allowlisted anonymized numeric nutrients/targets; returns explanation. No user or session identifiers, exclusions, preferences, history or user text. | Optional HTTPS provider adapter; timeout, validation and rate limit (NFR-04/06/16). |

The other stakeholders have concerns but do not directly interact with MealSwipe as runtime actors. No payment, ordering, medical diagnosis or live price service belongs to this system.

## 2. Container View

The following C4 container overview bridges the context and the application component diagram. C4 containers are execution boundaries, not necessarily separate Docker containers.

```mermaid
flowchart LR
    U["User<br/>Person"]
    subgraph S["MealSwipe software system"]
        W["CT-01 Web Client<br/>HTML, CSS, JavaScript"]
        A["CT-02 Web Application<br/>Python / Flask modular monolith"]
        D[("CT-03 Database<br/>PostgreSQL")]
        W -->|"IF-02 HTTP(S)"| A
        A -->|"SQL via owned repositories"| D
    end
    R["Recipe catalog source<br/>External system"]
    L["LLM provider<br/>External system, optional"]
    U -->|"IF-01"| W
    A -->|"E-01 file import or HTTPS"| R
    A -.->|"E-02 HTTPS"| L
```

| Container | Responsibility | Technology |
|---|---|---|
| CT-01 Web Client (BB-01) | Browser-based interaction; render data and capture inputs, including gesture alternatives. | HTML/CSS/JavaScript; Flask/Jinja templates served by CT-02 (template approach proposed). |
| CT-02 Web Application (BB-02 to BB-08) | Inbound routes, use-case orchestration and all domain rules in one modular monolith; external adapters. | Python/Flask; direct in-process calls through module interfaces. |
| CT-03 Database | Durable, owner-partitioned application records. Hosts separate logical data areas; no domain decisions. | PostgreSQL, accessed through module-owned repositories. |

## 3. Component View

The component diagram zooms into CT-02. CT-01 and CT-03 are supporting containers. Components BB-01, BB-03, BB-04, BB-05, BB-06 and BB-07 preserve the six conceptual components in the requirements specification; BB-02 and BB-08 make the web entry point and reusable pricing responsibility explicit. These are module boundaries, not independently deployed microservices.

```mermaid
flowchart TB
    W["CT-01 Web Client / BB-01"]
    subgraph A["CT-02 Web Application - Python / Flask process"]
        B02["BB-02 Web Application Adapter<br/>Routes and orchestration"]
        B03["BB-03 User Profile<br/>Accounts, preferences and history"]
        B04["BB-04 Recipe Catalog<br/>Validated recipe and price data"]
        B05["BB-05 Preference Engine<br/>Discovery, eligibility and swipes"]
        B06["BB-06 Health Evaluator<br/>Rule-based evaluation, optional LLM"]
        B07["BB-07 Meal Planner<br/>Generate and rank plans"]
        B08["BB-08 Shopping List and Pricing<br/>Quantity aggregation and costing"]
        B02 -->|"IF-03/04/05"| B03
        B02 -->|"IF-06"| B04
        B02 -->|"IF-08"| B05
        B02 -->|"IF-12"| B07
        B05 -->|"IF-06"| B04
        B05 -->|"IF-10"| B06
        B05 -->|"IF-13"| B08
        B07 -->|"IF-06"| B04
        B07 -->|"IF-09"| B05
        B07 -->|"IF-13"| B08
    end
    D[("CT-03 PostgreSQL<br/>Module-owned data")]
    R["External recipe catalog source"]
    L["External LLM provider, optional"]
    W -->|"IF-02"| B02
    B03 -->|"IF-14 SQL"| D
    B04 -->|"IF-14 SQL"| D
    B05 -->|"IF-14 SQL"| D
    B07 -->|"IF-14 SQL"| D
    B04 -->|"E-01"| R
    B06 -.->|"E-02"| L
```

Arrows point from the consumer of an interface to its provider. The labels identify the provided/required interface (see section 3.1). Module-owned repository adapters access CT-03; their ownership is specified below. IF-07, IF-11 and IF-15 are internal adapter ports. Dashed relationships are optional extensions, not core dependencies.

### 3.1 Component Responsibility, Interfaces, Data Ownership and Traceability

Each FR has exactly one primary accountable component. Supporting components implement presentation, orchestration or reusable policies without duplicating domain rules. Interfaces are logical contracts, not final Python signatures. The component that provides an interface owns its contract; the component that requires it consumes the contract. Internal adapter ports are identified explicitly. FR and UC IDs refer to the Sheet 2 requirements specification; Ext denotes an extension.

| Component | Responsibility | Provided Interfaces | Required Interfaces | Data Ownership | Functional Requirements | Use Cases |
|---|---|---|---|---|---|---|
| BB-01 Web Client | Present accessible forms, questions, dish cards, recipe details, plans, shopping lists and history. Capture user actions without authoritative filtering or calculations. | IF-01 WebUI: forms, swipe/buttons, validation messages and display (User). | IF-02 WebAPI (BB-02). | Transient UI state and session cookie; no persistent business data or credentials. | Primary: FR-06.1, FR-06.2, FR-06.3 (Ext), FR-17, FR-18 (presentation).<br>Supporting: FR-01.1 to FR-01.5, FR-02.1, FR-02.2, FR-03, FR-07, FR-08, FR-10, FR-16, FR-21, FR-22, FR-23 (Ext). | UC-01, UC-01a, UC-01b, UC-01c, UC-02, UC-02-1, UC-02-2, UC-03, UC-04, UC-04-1, UC-04-2, UC-05, UC-05-1, UC-05-2, UC-06, UC-07, UC-08 |
| BB-02 Web Application / Inbound Adapter | Route authenticated requests, coordinate component calls and transactions, propagate validation errors, enforce access and coordinate deletion and recomputation. | IF-02 WebAPI: account/profile, planning/discovery, recipe details, plan generation/save/history/list, optional progress and evaluation results over HTTP(S) (BB-01).<br>IF-15 TransactionPort: internal unit of work, commit or rollback multi-module changes. | IF-03 AccountPort, IF-04 ProfilePort, IF-05 HistoryPort (BB-03); IF-06 CatalogQueryPort (BB-04); IF-08 DiscoveryPort (BB-05); IF-12 PlanPort (BB-07); IF-15 TransactionPort (internal). | Request and transaction context only; no authoritative business data. | Primary: FR-01.4, FR-01.5, FR-09.<br>Supporting: FR-01.1, FR-01.2, FR-01.3, FR-02.1, FR-02.2, FR-03, FR-06.1 to FR-06.3, FR-07, FR-08, FR-10, FR-14 to FR-23. | UC-01, UC-01a, UC-01b, UC-01c, UC-02, UC-02-1, UC-02-2, UC-03, UC-04, UC-04-1, UC-04-2, UC-05, UC-05-1, UC-05-2, UC-06, UC-07, UC-08 |
| BB-03 User Profile | Manage accounts, authentication, sessions, dietary exclusions/defaults, saved-plan history and optional progress. | IF-03 AccountPort: register, sign in/out, authenticate/touch session, delete account; reject invalid or expired sessions.<br>IF-04 ProfilePort: get/update/delete profile and return owner-scoped snapshot.<br>IF-05 HistoryPort: save/list/reopen/delete plans; return used recipe IDs and optional progress (all BB-02).<br>IF-14 AccountRepository: internal persistence adapter. | IF-14 AccountRepository (internal; SQL to CT-03). | UserAccount, AuthenticatedSession, UserProfile, SavedPlan, saved ShoppingList/ShoppingListItem/PriceSnapshot and optional GamificationProgress. Persistent and owner-scoped; saved snapshots remain immutable. | Primary: FR-01.1, FR-01.2, FR-01.3, FR-02.1, FR-02.2, FR-21, FR-22, FR-23 (Ext).<br>Supporting: FR-01.4, FR-01.5, FR-09, FR-15. | UC-01, UC-01a, UC-01b, UC-01c, UC-02, UC-02-1, UC-02-2, UC-05, UC-05-2, UC-07, UC-08 |
| BB-04 Recipe Catalog | Normalize and validate imports; manage recipes, attribution, ingredients and prices; hide source-specific formats. | IF-06 CatalogQueryPort: read normalized recipe/details and consistent ingredient-price snapshot, including attribution and missing-price status (BB-02, BB-05, BB-07).<br>IF-07 CatalogSourcePort: internal source adapter fetches/converts records and prices, reports source failures.<br>IF-14 CatalogRepository: internal persistence adapter. | IF-07 CatalogSourcePort (internal); E-01 SourceData (external recipe catalog source; local file/fixture or HTTPS); IF-14 CatalogRepository (internal; SQL to CT-03). | RecipeProvider, Recipe, RecipeItem, Ingredient, IngredientPrice, import status/errors and catalog version; persistent normalized catalog. | Primary: FR-04.1, FR-04.2.<br>Supporting: FR-05, FR-06.1, FR-06.2, FR-10, FR-14, FR-15, FR-19, FR-20. | UC-04, UC-04-1, UC-05, UC-06 |
| BB-05 Preference Engine | Validate planning inputs; manage questions, answers, swipes and candidate pool; choose eligible next dish; recompute after changes. | IF-08 DiscoveryPort: start/update/delete sessions, validate inputs, recompute, answer/revise questions, switch to dishes, choose eligible card, record swipe and return liked candidates/version (BB-02).<br>IF-09 EligibilityPort: check current exclusions and cooking-time maximum; fail closed on missing/contradictory exclusion data (BB-07).<br>IF-14 DiscoveryRepository: internal persistence adapter. | IF-06 CatalogQueryPort (BB-04); IF-10 EvaluatorPort (BB-06); IF-13 PricingPort (BB-08); IF-14 DiscoveryRepository (internal; SQL to CT-03). | SwipeSession, PlanningInputs, CoarseQuestion, QuestionAnswer, Swipe, candidate pool/session version. Persistent acknowledged decisions; derived candidate data is not trusted from browser. | Primary: FR-03, FR-05, FR-07, FR-08, FR-10.<br>Supporting: FR-01.4, FR-01.5, FR-06.1, FR-06.2, FR-09, FR-14. | UC-02, UC-02-1, UC-02-2, UC-03, UC-04, UC-04-1, UC-04-2, UC-05 |
| BB-06 Health Evaluator | Calculate rule-based per-serving classifications and explanations; optional asynchronous LLM explanation, validation, timeout, source label and fallback. | IF-10 EvaluatorPort: immediate deterministic evaluation against per-meal targets, optional asynchronous explanation without changing classifications (BB-05).<br>IF-11 LLMExplanationPort (Ext): internal provider adapter validates response, applies rate limits and 3-second timeout. | IF-11 LLMExplanationPort (internal, Ext); E-02 ExplanationAPI (external LLM provider, Ext; HTTPS with fixed template and allowlisted numerical values/targets only). | Derived HealthEvaluation and short-lived optional evaluation jobs/results; no permanent independent store. | Primary: FR-11, FR-12 (Ext), FR-13 (Ext).<br>Supporting: FR-06.1, FR-06.3, FR-09. | UC-04, UC-04-2 |
| BB-07 Meal Planner | Generate exactly X distinct eligible liked recipes; rank feasible plans; calculate per-person nutrition totals and deviations; report explicit failure causes. | IF-12 PlanPort: generate using current session/profile/history snapshots; retrieve, invalidate or delete owner-scoped draft; return summary, shopping list and price snapshot or failure cause (BB-02).<br>IF-14 DraftRepository: internal persistence adapter. | IF-06 CatalogQueryPort (BB-04); IF-09 EligibilityPort (BB-05); IF-13 PricingPort (BB-08); IF-14 DraftRepository (internal; SQL to CT-03). | Unsaved MealPlan draft with original inputs, nutrition values, shopping list and price snapshot; owner-scoped persistence and version checks. Saved copy belongs to BB-03. | Primary: FR-14, FR-15, FR-16.<br>Supporting: FR-01.4, FR-01.5, FR-17, FR-18 (authoritative results), FR-19, FR-20, FR-21. | UC-05, UC-05-1, UC-05-2, UC-06 |
| BB-08 Shopping List and Pricing | Shared pure computation for per-serving estimates, ingredient scaling/aggregation, compatible-unit conversion and price calculation. | IF-13 PricingPort: estimate one serving, aggregate requested quantities, price against supplied snapshot with half-up cent rounding, return list/total or explicit missing price (BB-05, BB-07). | None; all required inputs are passed through IF-13. | No persistent data; returns computed ShoppingList, ShoppingListItem and PriceSnapshot value objects. Draft/saved data belong to BB-07/BB-03 respectively. | Primary: FR-19, FR-20.<br>Supporting: FR-06.1, FR-14, FR-15, FR-17, FR-21. | UC-04, UC-05, UC-05-1, UC-06 |

Interface and ownership rules:

- Domain modules exchange validated value objects and immutable snapshots rather than ORM entities or private database tables. All user-data operations enforce authenticated owner scope.
- IF-14 denotes the group of component-specific repository contracts, not a shared unrestricted database interface. BB-03, BB-04, BB-05 and BB-07 own their respective data areas in the same PostgreSQL database.
- BB-02 coordinates IF-03/04/05/08/12/15 for account deletion and transaction consistency. It supplies current owner-scoped discovery/profile/history snapshots to BB-07, which never reads BB-03 or BB-05 private tables.
- FR-17/18 presentation belongs to BB-01; authoritative calculations belong to BB-07. FR-09 is coordinated by BB-02, with actual candidate recomputation in BB-05 and evaluation in BB-06.
- IF-07 and IF-11 are internal provider adapter ports; E-01 and E-02 denote external interfaces. IF-15 is the internal transaction adapter. Optional evaluation jobs are versioned and invalidated when their associated session changes or is deleted.

## 4. Initial Deployment Diagram

The initial deployment view maps the building blocks to their proposed execution environments. The detailed allocation view, including deployed artifacts, infrastructure decisions, protocols and quality justification, is developed separately in Task 5.

```mermaid
flowchart LR
    subgraph U["User device"]
        W["Web browser<br/>CT-01 / BB-01 Web Client"]
    end
    subgraph H["Docker-capable application host"]
        P["Application container<br/>Python / Flask<br/>CT-02 / BB-02 to BB-08"]
        D[("Database container<br/>CT-03 PostgreSQL")]
        V["Persistent database volume"]
        P -->|"SQL"| D
        D -->|"Persistent storage"| V
    end
    R["External recipe catalog source"]
    L["External LLM provider (optional)"]
    W -->|"HTTP(S)"| P
    P -.->|"Optional HTTPS import"| R
    P -.->|"Optional HTTPS evaluation"| L
```

| Execution environment | Building blocks |
|---|---|
| User device / browser | CT-01, BB-01 Web Client |
| Application container / Flask process | CT-02, BB-02 to BB-08 |
| Database container / PostgreSQL | CT-03; persistent data owned by the application modules |

All backend components run in the same Flask application process. The recipe catalog supports a local data source, so core functionality does not require external service availability. Public deployment requires HTTPS.

