# MealSwipe – Requirements Specification

Software Architecture Lab WS 2026/27, Exercise Sheet 2 – Team Berlin

## Project overview

MealSwipe is a web application for weekly meal planning. The user answers a few coarse yes/no questions and then likes or dislikes dish cards by swiping. From the liked recipes, the system generates a plan of X meals that respects the user's dietary exclusions and budget, fits personal calorie and protein targets, and comes with a priced shopping list. Live prices, ordering, medical diets, and native apps are out of scope.

## How to navigate

1. Start with **requirements-specification.pdf**. It consolidates all results according to IEEE Std 830-1998.
2. Use the folders below for the individual artifacts. The PDF and the artifacts have the same content.
3. Use **traceability/traceability-matrix.md** to follow a requirement to its goals, use cases, and stakeholders, and to see all change requests and revisions.

## Folders

| Folder | Content |
|---|---|
| `requirements-specification.pdf` | Consolidated requirements specification (IEEE Std 830-1998) |
| `stakeholders/` | Stakeholder table with descriptions, concerns, conflicts, and prioritization; stakeholder matrix (importance vs. influence) |
| `sources/` | Requirements sources beyond the stakeholders and their relevance |
| `models/` | Domain model (UML class diagram and glossary), goal model (iStar 2.0), and use case diagram. Each model has its editable source and an exported PDF |
| `use-cases/` | Textual specifications of UC-04, UC-05, and UC-02-1 |
| `requirements/` | Functional (FR) and non-functional (NFR) requirements |
| `validation/` | Verification and validation report: checks, sources, issues, results, and assumptions |
| `traceability/` | Traceability matrix, change requests, and change log |
| `ai-usage/` | AI usage statement: tools, models, purposes, and verification |

## Identifiers

| Prefix | Element | Defined in |
|---|---|---|
| G, QG, T | Goal, quality goal, task | `models/goal-model.md` |
| UC | Use case | `models/use-case-diagram.md` |
| FR, NFR | Functional and non-functional requirement | `requirements/` |
| I | Change request | `traceability/traceability-matrix.md` |
| EU, HC, DR, … | Stakeholder | `traceability/traceability-matrix.md`, section 1.5 |

## Editable sources

- Domain model and use case diagram: Mermaid code in the Markdown files (renders on GitHub or with the Mermaid CLI).
- Goal model: piStar JSON in `goal-model.md`. Load it in piStar (`tool/index.html` of https://github.com/jhcp/piStar). `goalModel.svg` is the exported graphic.
