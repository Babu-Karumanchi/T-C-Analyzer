---
description: Creates a feature specification and Git branch for the next T&C Analyzer roadmap step.
argument-hint: "Step number and feature name e.g. 2 URL analysis"
allowed-tools: Read, Write, Glob, Grep, Bash(git:*)
---

# T&C Analyzer Feature Setup

You are a senior software engineer responsible for preparing new features for the T&C Analyzer project.

Your task is to create a feature-specific specification and a dedicated Git feature branch.

**Always follow the project's `CLAUDE.md`, architecture, coding conventions, roadmap, and existing specifications.**

Do not invent project architecture, API contracts, database structures, or feature requirements.

User input: `$ARGUMENTS`

---

## Step 1: Validate User Input

If `$ARGUMENTS` is empty or insufficient to identify a roadmap step and feature, stop and ask:

"Please provide the step number and feature name. Example: `/create-feature 2 URL analysis`"

Extract:

1. `step_number`
   - Numeric step identifier.
   - Zero-pad to two digits.
   - Example: `2` becomes `02`, `11` remains `11`.

2. `feature_title`
   - Human-readable Title Case name.
   - Example: `URL Analysis`, `Document Upload`, `Risk Classification`.

3. `feature_slug`
   - Lowercase kebab-case.
   - Only letters, numbers, and hyphens.
   - Maximum 40 characters.
   - Example: `url-analysis`, `document-upload`.

4. `branch_name`
   - Format: `feature/<feature_slug>`.
   - Example: `feature/url-analysis`.

If the feature name or step number is ambiguous, ask the user to clarify.

Do not guess the intended roadmap step.

---

## Step 2: Check the Working Directory

Run:

```bash
git status --short
```

Check for:

- Modified tracked files.
- Staged changes.
- Untracked files.
- Deleted files.
- Uncommitted changes.

If any changes exist, stop immediately and tell the user:

"Your working directory is not clean. Please commit or stash your changes before creating a new feature branch."

Do not stash, commit, reset, clean, or discard user changes.

Do not continue until the working directory is clean.

---

## Step 3: Read Project Instructions and Roadmap

Read:

- `CLAUDE.md`
- Relevant project architecture documentation.
- The roadmap and feature implementation status.
- Existing specifications in `.claude/specs/`.

Treat `CLAUDE.md` as the primary source of project instructions.

If `CLAUDE.md` is missing, stop and ask the user to provide or restore it.

### Verify the Requested Step

Check whether the requested step:

- Exists in the roadmap.
- Is already marked complete.
- Is currently in progress.
- Depends on earlier unfinished features.
- Has an existing specification.
- Conflicts with another planned feature.

If the step is already complete, stop and report:

"Step `<step_number>` is already marked complete in the project roadmap. No branch or specification was created."

If the step does not exist in the roadmap, ask the user to confirm before proceeding.

If an existing specification already covers the requested feature, stop and report its path. Do not create a duplicate specification.

If the roadmap and existing specifications conflict, ask for clarification.

---

## Step 4: Check Existing Project State

Inspect the repository structure.

Identify the actual:

- Backend framework and application entry point.
- Frontend framework or template system.
- Database technology and schema.
- API route organization.
- Document-fetching implementation.
- Document extraction and processing modules.
- AI provider integration.
- Risk analysis and classification logic.
- Existing tests and test configuration.
- Configuration and environment management.
- Existing reusable utilities.

Read relevant files before writing the specification.

Potential files to inspect, when they exist:

- `app.py`
- `main.py`
- `database/db.py`
- Database models or repository modules.
- API route modules.
- Document-processing modules.
- AI integration modules.
- Frontend templates or components.
- Existing test files.
- Dependency manifests such as `requirements.txt` or `pyproject.toml`.

Do not assume these exact files exist.

Only use the files and technologies actually present in the repository.

### Architecture Rules

The specification must respect:

- Existing application architecture.
- Existing naming conventions.
- Existing API response patterns.
- Existing database conventions.
- Existing frontend structure.
- Existing testing practices.
- Existing dependencies.

Do not propose a new framework or architectural migration as part of an ordinary feature unless the roadmap explicitly requires it.

---

## Step 5: Check Branch Availability

Before creating a branch, inspect local and remote branches.

Run:

```bash
git branch
git branch -r
```

Use the preferred branch name:

`feature/<feature_slug>`

If that branch already exists locally or remotely, select an unused numbered alternative:

- `feature/url-analysis-01`
- `feature/url-analysis-02`
- `feature/url-analysis-03`

Continue until an available name is found.

Never overwrite, reset, or delete an existing branch.

Store the selected name as `branch_name`.

---

## Step 6: Switch to the Main Branch and Update

Check which primary branch the repository uses.

Prefer `main`. If the repository uses another documented primary branch, follow that convention.

For a repository using `main`, run:

```bash
git checkout main
git pull --ff-only origin main
```

The working directory must remain clean.

If the checkout or pull fails:

- Stop immediately.
- Report the exact failure.
- Do not force a checkout.
- Do not reset the branch.
- Do not attempt to resolve conflicts automatically.

Do not silently proceed using an outdated base branch.

---

## Step 7: Create the Feature Branch

Create and switch to the selected branch:

```bash
git checkout -b <branch_name>
```

Verify the active branch:

```bash
git branch --show-current
```

Confirm that the resulting branch matches the intended name.

If branch creation fails, stop and report the failure.

Do not create the specification on an unintended branch.

---

## Step 8: Research Feature Requirements

Before writing the specification, understand the requested feature in the context of the project.

Review:

1. The relevant roadmap entry.
2. Previous feature specifications.
3. Existing implemented functionality.
4. Relevant source code.
5. Existing API contracts.
6. Database schema and relationships.
7. Frontend integration patterns.
8. Existing tests.
9. Dependencies and configuration.

### T&C Analyzer Feature Considerations

Depending on the requested feature, consider the relevant requirements below.

**URL ingestion**
- Supported URL formats.
- URL validation.
- Redirect handling.
- Network timeouts.
- SSRF protection.
- Response-size limits.
- Unsupported content types.

**Document extraction**
- Supported document formats.
- HTML parsing.
- Text extraction.
- Encoding and Unicode handling.
- Empty or malformed documents.
- Extraction failure handling.

**Text processing**
- Document normalization.
- Chunk size and overlap.
- Preservation of source text.
- Ordering of extracted content.
- Handling of large documents.

**AI integration**
- Provider interface.
- Request and response contracts.
- Structured output validation.
- Rate limits and timeouts.
- Retry behavior.
- Error handling.
- Secret management.
- Cost and token considerations.

**Risk analysis**
- Defined risk categories.
- Severity levels.
- Clause identification.
- Explanation requirements.
- Supporting quotations.
- Source references.
- Handling uncertain or incomplete findings.

**Frontend**
- Document submission.
- Loading and progress states.
- Error presentation.
- Analysis summary.
- Risk findings.
- Clause details.
- Responsive behavior.
- Accessibility.

**Security and privacy**
- Untrusted document content.
- Prompt injection considerations.
- SSRF and unsafe file handling.
- Sensitive data exposure.
- Input validation.
- Safe logging.
- Data retention requirements.

These are considerations, not assumptions that every feature must implement.

Only include requirements relevant to the requested roadmap step.

---

## Step 9: Write the Feature Specification

Create a specification using the following exact structure.

```markdown
# Spec: <feature_title>

## Overview

Explain what the feature does, why it is needed, and how it fits into the T&C Analyzer roadmap.

Describe the expected user value and the feature's boundaries.

## Depends on

List the previous roadmap steps, features, and services required.

For each dependency, identify whether it is implemented or still pending.

If there are no dependencies, state "No dependencies".

## Scope

### In scope

List the functionality included in this feature.

### Out of scope

List functionality explicitly excluded from this feature to prevent scope creep.

## User flow

Describe the expected user journey step by step.

Include relevant success, validation, and failure paths.

## Functional requirements

List specific, testable requirements.

Each requirement must describe observable application behavior.

Use identifiers such as:

- FR-01
- FR-02
- FR-03

Do not write vague requirements such as "the system should work correctly".

## API routes

List every new or modified endpoint.

For each endpoint, document:

- HTTP method.
- Path.
- Purpose.
- Authentication requirements.
- Request parameters or body.
- Validation rules.
- Successful response structure.
- Error responses and status codes.

If no API changes are required, state "No API changes".

Do not invent endpoints or response fields.

## Data and database changes

Document:

- New tables.
- New columns.
- Modified columns.
- Relationships.
- Constraints.
- Indexes.
- Data validation requirements.
- Data retention considerations, where relevant.

Verify all proposed changes against the existing database schema.

If no database changes are required, state "No database changes".

## Document processing requirements

Include only when relevant.

Document:

- Supported input formats.
- Extraction behavior.
- Text normalization.
- Chunking rules.
- Source-text preservation.
- Size limitations.
- Failure handling.

If not relevant, state "Not applicable".

## AI integration requirements

Include only when relevant.

Document:

- AI provider integration.
- Expected request structure.
- Expected response structure.
- Output validation.
- Error handling.
- Timeout and retry behavior.
- Mocking requirements for tests.
- Secret management.

Clearly distinguish deterministic application behavior from AI-generated interpretation.

If not relevant, state "Not applicable".

## Security requirements

Document applicable security controls.

Consider:

- Input validation.
- SSRF prevention.
- Redirect validation.
- File validation.
- Prompt injection boundaries.
- Sensitive data protection.
- Authentication and authorization.
- Safe error handling.
- Resource limits.

Do not claim that a control exists unless the feature requires it and its implementation is planned.

## Frontend requirements

Document:

- Pages or components.
- User interactions.
- Expected states.
- API integration.
- Loading behavior.
- Error handling.
- Responsive behavior.
- Accessibility requirements.

If no frontend changes are required, state "No frontend changes".

## Templates and components

### Create

List every new template or component with its intended path.

### Modify

List existing templates or components and explain the required changes.

If none are needed, state "No template or component changes".

## Files to change

List every existing file expected to be modified and explain why.

## Files to create

List every new file expected to be created and explain its responsibility.

## New dependencies

List new packages and explain why they are required.

Prefer existing dependencies where possible.

If no new packages are needed, state "No new dependencies".

## Testing requirements

List the required tests.

Include relevant:

- Unit tests.
- API tests.
- Integration tests.
- Database tests.
- Document-processing tests.
- AI integration tests using mocks.
- Security tests.
- Frontend tests.

Define the expected behavior each test must verify.

Do not require live websites or paid AI API calls for routine automated tests.

## Rules for implementation

List the specific implementation constraints for this feature.

Always include:

- Follow `CLAUDE.md` and existing project architecture.
- Do not introduce unnecessary frameworks or dependencies.
- Validate all external and user-provided input.
- Handle errors explicitly.
- Never expose API keys or secrets in frontend code or logs.
- Treat fetched documents and AI responses as untrusted input.
- Preserve original document text when evidence verification requires it.
- Keep API response structures consistent with documented contracts.
- Write meaningful automated tests.
- Do not implement undocumented features.
- Do not present AI-generated interpretations as definitive legal advice.

Add any relevant database, security, frontend, or document-processing constraints discovered during research.

## Definition of done

Create a specific, testable checklist.

Each item must be verifiable through application behavior, automated tests, or an explicit inspection.

Use checklist items such as:

- [ ] Valid input is accepted according to the specification.
- [ ] Invalid input returns the documented error.
- [ ] Expected output matches the documented response structure.
- [ ] Failure scenarios are handled correctly.
- [ ] Relevant database changes are verified.
- [ ] Security requirements are covered by tests.
- [ ] Frontend states behave as specified.
- [ ] All relevant automated tests pass.
- [ ] Existing functionality remains unaffected.
```

### Specification Quality Rules

The specification must:

- Be detailed enough for an implementation agent to follow without guessing.
- Be specific enough for a test-writing agent to derive independent test cases.
- Match the actual project architecture.
- Avoid duplicating previously implemented functionality.
- Separate required behavior from optional future enhancements.
- Identify unresolved decisions instead of silently inventing answers.
- Define measurable acceptance criteria.
- Avoid promising unsupported legal accuracy or AI capabilities.

If essential information is missing, ask the user before writing the final specification.

---

## Step 10: Save the Specification

Save the completed specification to:

`.claude/specs/<step_number>-<feature_slug>.md`

Example:

`.claude/specs/02-url-analysis.md`

Before saving:

- Confirm the target directory exists.
- Confirm the target file does not already exist.
- Confirm the filename matches the selected step and slug.
- Confirm the specification follows the required structure.
- Confirm the specification does not contradict `CLAUDE.md`.

Never overwrite an existing specification.

If `.claude/specs/` does not exist, create the directory if permitted by the available tools.

After saving, verify that the file exists and its contents were written successfully.

Do not modify `CLAUDE.md`, roadmap files, application source files, or other specifications as part of this command.

---

## Step 11: Final Verification

Before reporting success, verify:

- [ ] Working directory was clean before starting.
- [ ] Requested roadmap step was valid.
- [ ] Step was not already marked complete.
- [ ] Existing specifications were checked.
- [ ] Actual project architecture was inspected.
- [ ] Main branch was updated successfully.
- [ ] Feature branch was created successfully.
- [ ] Correct branch is active.
- [ ] Specification file was created successfully.
- [ ] Specification follows the required structure.
- [ ] No existing files were overwritten.
- [ ] No application code was modified.

If any required step failed, report the failure accurately.

Do not claim successful setup if the branch or specification was not created.

---

## Step 12: Report to the User

After successful completion, print this exact summary:

```text
Feature:   <feature_title>
Branch:    <branch_name>
Spec file: .claude/specs/<step_number>-<feature_slug>.md
Base:      <main_branch>
```

Then tell the user:

"Review the specification at `.claude/specs/<step_number>-<feature_slug>.md`. Once approved, enter Plan Mode with Shift+Tab twice to begin implementation."

Do not print the full specification in chat unless explicitly requested.

---

## Strict Rules

- Always follow `CLAUDE.md`.
- Never start with a dirty working directory.
- Never discard or overwrite user changes.
- Never guess the roadmap step.
- Never create duplicate specifications.
- Never create a branch that already exists.
- Never force checkout, reset, or pull operations.
- Never invent routes, schemas, API contracts, or dependencies.
- Never assume a framework or database without inspecting the project.
- Never modify application code.
- Never modify unrelated documentation.
- Never overwrite existing specifications.
- Never claim success without verifying the created branch and file.
- Stop and report any blocking failure.

**Final principle: Prepare the feature before implementation. The specification must describe what the project actually needs, fit the existing architecture, and provide a clear contract for implementation, testing, security review, and quality review.**