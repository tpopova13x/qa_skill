# Check Requirements

This asset provides instructions for validating and checking requirements completeness.

## Purpose
Analyze provided requirements and available context to identify gaps, ambiguities, inconsistencies, and missing testable details.

## Implementation
Use user-provided requirements and consolidated context from `references/context.md`.
Review both explicit and implicit requirements, compare them against available documentation and tests in `references/context.md`, and flag areas that need clarification before test design.

## Output Format
Output each identified issue in this exact structure:

`Requirement: <value>`
`Issue Type: <value>`
`Severity: <value>`
`Summary: <value>`
`Recommendation: <value>`
`References: <value>`

## Integration
- **Input**:
  - User-provided requirements
  - Consolidated context from `references/context.md`
- **Output**: Requirement analysis ready for clarification
- **Context**: `references/context.md`

### Output Rules
1. Print one complete issue block per identified requirement issue.
2. Keep field order exactly as defined above.
3. If a value is missing, print `N/A` for that field.
4. Do not omit `Issue Type`, `Severity`, `Summary`, `Recommendation`, or `References`.
5. `Issue Type` should be specific, such as `Missing Requirement`, `Ambiguity`, `Conflict`, `Incomplete Specification`, or `Dependency`.
6. `Severity` should reflect impact, such as `High`, `Medium`, or `Low`.
7. `Summary` must be concise and explain why the requirement is insufficient or risky.
8. `Recommendation` must describe what clarification or additional detail is needed.
9. `References` should cite relevant documentation, tests, or source material; use `N/A` if none are available.
10. Print a blank line between issue blocks.

### Example
`Requirement: The API shall validate uploaded files using MD5.`
`Issue Type: Incomplete Specification`
`Severity: High`
`Summary: The requirement does not define whether MD5 is mandatory or optional, nor what response is expected when the checksum does not match.`
`Recommendation: Clarify whether MD5 validation is required or optional, and specify the expected error response when checksum validation fails.`
`References: N/A`
