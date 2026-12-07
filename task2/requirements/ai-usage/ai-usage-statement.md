# AI Usage Statement


| Task | Usage | Model / Tool | Purpose |
|---|---|---|---|
| 2 | Medium | ChatGPT (GPT-6.2) | Supporting the identification of relevant stakeholders, refining stakeholder descriptions and concerns and identifying potential conflicts. |
| 3 | High | ChatGPT (GPT-6.2) | Supporting the identification of relevant requirements sources, including existing systems, regulations and standards. |
| 4 | High | ChatGPT (GPT-6.2) | Supporting the identification of domain classes, attributes, and relationships based on stakeholder concerns and requirements, and refining the conceptual UML class diagram and domain glossary. |
| 7 | High | Claude Code (Claude Opus 5.5) | Gathering and reconciling the functional requirements with all other artifacts: splitting compound FRs, defining terms, adding missing FRs, and adding traces to goals, use cases, and stakeholders. Opus was chosen because this needs the context of many artifacts from different tasks at once and careful reasoning about consistency. |
| 8 | High | Claude Code (Claude Opus 5.5) | Reconciling the non-functional requirements with the FRs, the PIBA, and ISO/IEC 25010:2023: sub-characteristics, verifiable criteria, and the new NFR-17. Opus was chosen for the same reason as in Task 7. |
| 9 | None / Low | ChatGPT (GPT-6.2) | Since the main goal of task 9 is to validate potential mistakes or hallucinations from LLMs, this task will mainly be executed by hand without AI assistance. However, AI may be useful to identify first hints towards conflicting or contradicting requirements and models. Human revision is still needed as a major part. |
| 10 | High | Claude Code (Claude Opus 5.5) | Drafting the traceability matrix and listing missing/conflicting links between the artifacts. Create issues where artifacts are inconsistent.
