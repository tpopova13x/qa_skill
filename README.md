# QA Assistant Skill

`qa_assistant` is an end-to-end assistant for QA analysis and test design. It helps testers quickly move from a user request or feature idea to searchable evidence, requirement quality checks, and implementation-ready test scenarios.

It reduces manual research time, keeps requirement interpretation consistent, and improves traceability between requirements, source knowledge, and generated test coverage.

`qa_assistant` has 3 capabilities:

### 1. Search All Sources
Uses `assets/search_all.md` to search across GitLab documentation, Confluence, and Xray, then presents consolidated results to the user.

Output: Search Results (Title / URL / Summary per item)

### 2. Check Requirements
Uses `assets/check_requirements.md` to analyze user-provided requirements against collected context and identify gaps, ambiguities, and missing details.

Output: Lacking Requirements (Requirement / Issue Type / Severity / Summary / Recommendation / References)

### 3. Create Tests
Uses `assets/create_tests.md` to generate test cases from requirements and collected context.

Output: Generated Test Cases (Test ID / Title / Requirement / Preconditions / Steps / Expected Results / Priority / Risk)

## Copilot Context

To efficiently execute the three capabilities, `qa_assistant` gathers relevant information from multiple sources to create a comprehensive context for Copilot. This includes:

- **User documentation**: Searches `documentation/docs`, `python-api/docs`, and `python-api/profiler_api_tests` for relevant information. The corresponding projects are cloned locally and searched using `assets/gitlab.md`.
- **Internal documentation**: Uses the Confluence API to search for pages and content matching the user query.
- **Existing tests**: Uses the Xray API to search for test cases, requirements, and issues matching the user query.

## How It Works

![Flow diagram](flow.png)

### Description

1. **Context creation** — `SKILL.md` gathers data from all sources:
   - `assets/gitlab.md` searches `documentation/docs`, and `python-api/docs`, and `python-api/profiler_api_tests`.
   - `scripts/context.py` calls `confluence_client.py` and `xray_client.py` to search Confluence and Xray.
   - All results are appended to `references/context.md`.
2. **Routing** — `SKILL.md` identifies user intent and routes to one asset file.
3. **Output** — The selected asset reads `references/context.md` and produces structured output.

## Configuration

### 1. Clone repositories

```
git clone https://gitlab-pro.ch.genedata.com/profiler/documentation
git clone https://gitlab-pro.ch.genedata.com/off-core/python/python-api
```

After cloning, add repositories to qa_assistant project via File > New > Module from Existing Sources in your IDE, and select the cloned folders.

### 2. Configure environment variables

Create `scripts/.env` with the following parameters:

#### Confluence

| Variable | Description |
|---|---|
| `CONFLUENCE_URL` | Base URL of the Confluence instance (e.g. `https://company.atlassian.net/wiki`) |
| `email` | Email used for Confluence API authentication |
| `API_TOKEN` | Confluence API token |
| `SPACE_KEY` | Confluence space key to search in (default: `GPT`) |

#### Xray

| Variable | Description |
|---|---|
| `XRAY_CLIENT_ID` | Xray Cloud API client ID |
| `XRAY_CLIENT_SECRET` | Xray Cloud API client secret |
| `XRAY_JQL` | Optional base JQL filter (e.g. `project = "Test Management"`) |

## Folder Structure

```
.github/skills/qa_assistant/
├── SKILL.md
├── assets/
│   ├── check_requirements.md
│   ├── create_tests.md
│   ├── gitlab.md
│   └── search_all.md
├── references/
│   └── context.md
└── scripts/
    ├── .env-example
    ├── confluence_client.py
    ├── context.py
    └── xray_client.py
```
