# Create Tests on Requirements

This asset provides instructions for generating test cases based on requirements.

## Purpose
Generate clear, traceable test cases from provided requirements and available context.

## Implementation
Use provided requirements and consolidated context from `references/context.md`.
Generate coverage for the most relevant scenarios, including positive, negative, integration, regression, and edge cases.

## Output Format
Output each generated test case in this exact structure:

`Test ID: <value>`
`Title: <value>`
`Requirement: <value>`
`Preconditions: <value>`
`Steps:`
`1. <step>`
`2. <step>`
`Expected Results:`
`1. <result>`
`2. <result>`
`Priority: <value>`
`Risk: <value>`

## Integration
- **Input**:
  - User-provided requirements
  - Consolidated context from `references/context.md`
- **Output**: Generated test cases ready for implementation or import into a test management tool
- **Context**: `references/context.md`

### Output Rules
1. Print one complete test case block per test.
2. Keep field order exactly as defined above.
3. If a value is missing, print `N/A` for that field.
4. Do not omit `Requirement`, `Preconditions`, `Priority`, or `Risk`.
5. Include numbered `Steps` and numbered `Expected Results` for every test case.
6. Make expected results specific and measurable.
7. Ensure each requirement is covered by at least one test case.
8. Include positive, negative, and edge-case coverage when relevant.
9. Print a blank line between test cases.
