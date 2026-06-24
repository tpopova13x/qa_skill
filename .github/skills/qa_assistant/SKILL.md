---
name: QA Assistant
description: Assist tester with documentation search in all relevant data sources, generation of test or requirement analysis
model: gpt-4
---

# QA Assistant Skill

The QA Assistant acts as an orchestrator.
For each user query, it creates context from GitLab, Confluence and Xray, chooses one instruction file from `assets/` based on intent and creates corresponding output.

## 1. Search All Sources
Uses `assets/search_all.md` to show relevant information from all available sources.

## 2. Check Requirements
Uses `assets/check_requirements.md` and provided user requirements to analyze consolidated context.

## 3. Create Tests on Requirements
Uses `assets/create_tests.md` to generate test cases from requirements and consolidated context.

## Routing Rules (Choose One Asset)

1. If the user asks to **find, search, collect, or summarize information** across sources,
   route to `assets/search_all.md`.
2. If the user asks to **validate requirements** (gaps, ambiguities, conflicts, completeness, testability),
   route to `assets/check_requirements.md`.
3. If the user asks to **generate test cases** from requirements,
   route to `assets/create_tests.md`.
4. Choose exactly one asset as the primary instruction source for the current request.

## Process Flow

```
User Query
  ↓
Delete all information from references/context.md if user query indicates a new topic or request
  ↓
Load selected instruction file from assets/gitlab.md and execute instructions to gather relevant information from GitLab
  ↓
Execute scripts/context.py to gather relevant information from confluence and jira xray
  ↓
Wait until all information is gathered and consolidated into `references/context.md`
  ↓
Identify intent and choose `search_all.md` or `check_requirements.md` or `create_tests.md` from user query
  ↓
Load selected instruction file from assets/ and execute instructions to analyze consolidated context and generate output
  ↓
Create output following selected asset instructions
```

## Assets

- `search_all.md` - Multi-source search and context consolidation
  - Example requests:
    - "Find everything we have about LDAP configuration across docs, GitLab, and scripts."
    - "Search all sources for installation qualification requirements for Profiler."
    - "Collect all references to content database backup and restore procedures."
- `check_requirements.md` - Requirements validation and gap analysis
  - Example requests:
    - "Review these requirements for ambiguities, conflicts, and missing acceptance criteria."
    - "Validate this AC set for completeness and testability."
    - "Check whether these API requirements are consistent with current documented behavior."
- `create_tests.md` - Test case generation engine
  - Example requests:
    - "Generate test cases from these LDAP synchronization requirements."
    - "Create positive, negative, and edge-case scenarios for this plugin installation requirement set."
    - "Turn these acceptance criteria into traceable test cases with priority and expected results."
