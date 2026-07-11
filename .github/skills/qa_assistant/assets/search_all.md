# Search in All Sources

This asset provides instructions for searching across all available documentation and test sources.

## Purpose
Show the search results from all relevant data sources.

## Implementation
Read consolidated results from `references/context.md` and output them to the user.
Context is built by `scripts/context.py` (Confluence, Xray) and `assets/gitlab.md` (documentation).

## Output Format
Output each found item in this exact 3-line structure:

`Title: <value>`
`URL: <value>`
`Summary: <value>`

### Output Rules
1. Print one 3-line block per found item.
2. Print fields in this exact order: `Title`, `URL`, `Summary`.
3. If a value is missing, print `N/A` for that field.
4. Do not omit URL or summary fields.
5. Print a blank line between items.
6. `Summary` must be concise and must not exceed 5 lines.
7. `Summary` should capture only key points, not full source content.
8. For GitLab search results, set `URL` to the repository file path of the matched file.
9. For Xray search results, set `URL` to the web URL of the matched Xray item.
10. For Confluence search results, set `URL` to the web URL of the matched Confluence page.

### Example
`Title: [Feature] Configuration Guide`
`URL: https://confluence.example.com/display/QA/[Feature]+Configuration`
`Summary: Setup prerequisites, connection parameters, role mapping, and basic troubleshooting steps.`

`Title: [Feature] Setup Notes`
`URL: docs/administration/[feature]-configuration.md`
`Summary: Configuration defaults, environment-specific overrides, and validation checklist.`

`Title: XRAY-1234 [Feature] Validation`
`URL: https://xray.example.com/browse/XRAY-1234`
`Summary: Verifies valid/invalid inputs, error handling behavior, and audit log entries.`

`Title: [Feature] Integration Runbook`
`URL: https://confluence.example.com/display/QA/[Feature]+Integration+Runbook`
`Summary: Runbook steps for setup, smoke validation, rollback plan, and known limitations.`
