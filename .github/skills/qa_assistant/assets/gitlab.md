# Search GitLab Documentation

This asset provides instructions for searching user documentation stored in the repository.

## Configuration

Set the directories to search by updating the list below:

- `docs/` — user documentation
- `api/docs/` — API documentation
- `api/tests/` — API test examples

## Purpose
Search configured documentation directories for information relevant to the requested query and collect matching results.

## Implementation
Search only within the directories listed in the **Configuration** section above.
Identify the most relevant matching markdown files or sections for the user query.
For each relevant result, extract the document title or section title, the repository file path, and a concise summary.
Append the collected output to `references/context.md`.

## Output Format
Output each found item in this exact 3-line structure:

`Title: <value>`
`URL: <value>`
`Summary: <value>`

### Output Rules
1. Print one 3-line block per found item.
2. Print fields in this exact order: `Title`, `URL`, `Summary`.
3. For GitLab results, set `URL` to the repository file path of the matched file under the configured search roots.
4. If a value is missing, print `N/A` for that field.
5. Do not omit `URL` or `Summary`.
6. `Summary` must be concise, relevant to the query, and must not exceed 5 lines.
7. `Summary` should capture only the most important matching information, not the full document content.
8. Print a blank line between items.
9. Append the final output blocks to `references/context.md`.

### Example
`Title: [Feature] Configuration`
`URL: docs/administration/[feature]-configuration.md`
`Summary: Describes setup prerequisites, connection settings, user mapping behavior, and validation guidance.`

`Title: [Component] Guide`
`URL: api/docs/source/guide.rst`
`Summary: Describes API usage patterns including authentication, data handling, and workflow interactions.`

`Title: test_[feature]`
`URL: api/tests/integration/test_[feature].py`
`Summary: Provides integration test examples for [feature] functionality and expected behavior.`
