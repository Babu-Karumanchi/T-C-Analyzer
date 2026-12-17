---
description: Runs parallel security and quality code reviews for a specific T&C Analyzer feature. Pass the specification name as an argument, e.g. /code-review-feature 03-url-analysis.
argument-hint: "<spec-name>"
allowed-tools: Bash(git diff), Bash(git diff --staged), Bash(git status --short), Read, Glob, Grep, Task
---

# T&C Analyzer Feature Code Review

Run the complete code review pipeline for the feature specified in `$ARGUMENTS`.

The review must independently evaluate the changed code from two perspectives:

1. **Security:** Identify vulnerabilities, unsafe data handling, and security regressions.
2. **Quality:** Evaluate correctness, maintainability, architecture, reliability, and project conventions.

Both reviews must run in parallel and use the same feature specification and combined Git diff.

Do not modify application code during the review.

---

## Argument Validation

If no argument is provided, stop immediately and respond:

"Please provide a spec name. Usage: `/code-review-feature <spec-name>` e.g. `/code-review-feature 03-url-analysis`"

Validate that the argument:

- Identifies a single specification file.
- Does not contain path traversal sequences.
- Does not contain directory separators or an unexpected file extension.
- Can be safely resolved under `.claude/specs/`.

Expected specification path:

`.claude/specs/$ARGUMENTS.md`

If the argument is invalid, stop and explain the expected format.

---

## Pre-flight Check

Complete every pre-flight check before invoking either reviewer.

### 1. Verify the Specification

Check that the requested specification exists:

`.claude/specs/$ARGUMENTS.md`

If it does not exist, stop immediately and report:

"Specification not found: `.claude/specs/$ARGUMENTS.md`. Create or provide the correct specification before running the review."

Do not continue with an assumed specification.

### 2. Collect Git Changes

Collect both:

- Unstaged changes using `git diff`.
- Staged changes using `git diff --staged`.

Also inspect `git status --short` to understand which files are modified, added, deleted, or untracked.

Combine the staged and unstaged diffs into one review context.

Do not use `git diff HEAD` as a substitute for collecting the two diffs separately.

### 3. Check for Empty Changes

If both staged and unstaged diffs are empty, stop immediately and respond:

"No changes detected. Implement the feature before running code review."

Untracked files are not automatically included in Git diffs. If relevant untracked files exist, identify them and report that they are not covered by the review. Do not silently claim they were reviewed.

### 4. Establish Review Scope

Identify:

- Changed files.
- Added files.
- Deleted files.
- Renamed files, if present.
- Relevant application dependencies.
- Related tests.
- Relevant project documentation.

Read the requested specification before invoking reviewers.

The diff defines the review scope. Source files and documentation provide context.

Reviewers must focus on changed code and the directly affected behavior. Do not turn the review into an unrestricted audit of unrelated legacy code.

---

## Step 1: Parallel Review

Invoke both subagents simultaneously.

Do not wait for one reviewer to finish before starting the other.

Both agents must receive:

- Feature name: `$ARGUMENTS`.
- Complete combined staged and unstaged diff.
- Specification: `.claude/specs/$ARGUMENTS.md`.
- Changed-file list.
- Relevant source files and project documentation.
- Instruction to review only the changed code and directly affected behavior.

### Reviewer A: Security Review

Agent:

`tc-analyzer-security-reviewer`

Provide:

- Combined Git diff.
- Feature specification.
- Relevant application entry points.
- API routes and middleware.
- URL fetching and document-processing modules.
- AI integration and provider handling.
- Database and repository modules.
- Relevant configuration and dependency files.

Instruction:

"Review only the changed code and directly affected behavior for security vulnerabilities. Do not comment on general code quality, style, or maintainability.

Evaluate the changes in the context of the T&C Analyzer's architecture and documented requirements.

Pay particular attention to:

1. URL validation and server-side request forgery (SSRF).
2. Redirect validation and private/internal IP access.
3. Unsafe HTML parsing and document processing.
4. Injection risks and unsafe SQL queries.
5. Prompt injection and untrusted document content.
6. AI provider API key and secret exposure.
7. Sensitive data leakage through logs, errors, or API responses.
8. Authentication and authorization, where applicable.
9. File upload validation and unsafe file handling, where applicable.
10. Resource exhaustion, oversized documents, and denial-of-service risks.
11. Unsafe deserialization or parsing of external responses.
12. Insecure CORS, session, and security configuration changes.
13. Dependency and configuration risks introduced by the diff.

For every finding, provide:

- Severity: Critical, High, Medium, or Low.
- Exact file and line number.
- The vulnerable behavior.
- A realistic exploitation scenario.
- The potential impact.
- A concrete remediation.

Only report actionable findings supported by the code and project context.

Do not report hypothetical issues as confirmed vulnerabilities.

If no actionable security findings exist, explicitly state that no security findings were identified in the reviewed changes. Do not claim that the application is completely secure."

### Reviewer B: Quality Review

Agent:

`tc-analyzer-quality-reviewer`

Provide:

- Combined Git diff.
- Feature specification.
- Relevant application entry points.
- API routes and service modules.
- Document-processing modules.
- AI integration modules.
- Database and repository modules.
- Relevant frontend templates or components.
- Existing tests and project conventions.

Instruction:

"Review only the changed code and directly affected behavior for implementation quality, correctness, architecture, and maintainability.

Do not report security vulnerabilities or perform a security review.

Evaluate:

1. Specification and acceptance-criteria compliance.
2. Correctness of application behavior.
3. Separation of responsibilities.
4. API contract consistency.
5. Error handling and failure recovery.
6. Input and output validation.
7. Async behavior and resource management.
8. Database interaction and transaction handling.
9. Document extraction and text-processing correctness.
10. AI response parsing and structured output handling.
11. Logging and diagnostic quality.
12. Code duplication and unnecessary complexity.
13. Naming, readability, and maintainability.
14. Test coverage and meaningful assertions.
15. Regression risks.
16. Compatibility with existing project architecture.

Check that the implementation does not:

- Introduce undocumented behavior.
- Return inconsistent response structures.
- Silently discard important errors.
- Hide failures behind generic success responses.
- Create unnecessary coupling.
- Duplicate existing functionality.
- Leave incomplete or unreachable code.
- Break existing functionality.

Classify the overall quality result as one of:

- APPROVED
- APPROVED WITH SUGGESTIONS
- CHANGES REQUESTED

For each finding, provide:

- Severity or priority.
- Exact file and line number.
- Description of the issue.
- Why it matters.
- Recommended correction.

Do not report stylistic preferences as mandatory changes.

Distinguish actual defects from optional improvements."

---

## Step 2: Review Completion and Validation

Wait until both reviewers have completed.

Before producing the final report, verify:

- Security reviewer returned a substantive result.
- Quality reviewer returned a substantive result.
- Both reviewed the same feature specification.
- Both received the same combined diff.
- Findings refer to files and lines within the reviewed scope.
- No reviewer silently skipped relevant changed files.

If either reviewer:

- Fails to execute.
- Returns no output.
- Cannot access the required context.
- Does not complete its assigned review.

Stop the unified review process.

Report the failure clearly and state that the review is incomplete.

Do not present a partial review as a completed code review.

Do not invent missing reviewer findings.

---

## Step 3: Unified Review Report

Combine the two reviewer outputs into one report.

Remove duplicate findings.

If both reviewers identify the same issue from different perspectives, merge the finding while preserving both explanations.

Do not remove distinct findings simply because they reference the same file.

Use the following structure:

# Code Review Report: $ARGUMENTS

## 1. Review Summary

Include:

- Feature name.
- Specification reviewed.
- Number of changed files.
- Security review status.
- Quality review status.
- Total actionable findings.
- Overall verdict.

## 2. Security Findings

Present the complete security review output.

Group findings by severity:

- Critical.
- High.
- Medium.
- Low.

For each finding, include its file, line number, explanation, impact, and remediation.

If no actionable findings exist, state:

"No actionable security findings were identified in the reviewed changes."

## 3. Quality Findings

Present the complete quality review output.

Group findings into:

- CHANGES REQUESTED.
- APPROVED WITH SUGGESTIONS.

Include the exact location, behavior, impact, and recommended correction.

If no actionable quality issues exist, state that explicitly.

## 4. Combined Action Plan

Create an ordered checklist of required corrections and optional improvements.

Prioritize in this order:

1. Critical security vulnerabilities.
2. High security vulnerabilities.
3. Quality CHANGES REQUESTED findings.
4. Medium security vulnerabilities.
5. Low security vulnerabilities.
6. Quality APPROVED WITH SUGGESTIONS items.

Each action must include:

- Finding reference.
- File and line number.
- Required change.
- Reason for the change.

Do not include duplicate tasks.

Clearly distinguish mandatory fixes from optional improvements.

## 5. Overall Verdict

Choose exactly one:

### APPROVED

No blocking security or quality findings were identified.

The reviewed changes are ready to commit, subject to the stated review scope.

### APPROVED WITH SUGGESTIONS

No blocking issues were identified, but non-blocking improvements remain.

The changes can be committed, with suggestions addressed in future work.

### CHANGES REQUESTED

One or more blocking security or quality findings require correction before committing.

The action plan must be addressed and the changes reviewed again.

### REVIEW INCOMPLETE

One or both reviewers failed, returned no substantive output, or could not review the required scope.

Do not treat an incomplete review as approval.

---

## Step 4: Ask for Approval

After presenting the complete report, ask:

"Do you want me to implement the action plan now?"

Wait for explicit user confirmation.

Do not modify files, run automated fixes, or make any code changes before approval.

If the user declines, end the workflow without modifying anything.

If the user approves, implement only the agreed action plan.

---

## Step 5: Implementation After Approval

Once explicit approval is received:

1. Re-read the affected files.
2. Verify that the findings still apply.
3. Implement the approved corrections.
4. Keep changes limited to the action plan.
5. Do not introduce unrelated refactoring.
6. Preserve existing project conventions.
7. Run relevant tests if execution is authorized and available.
8. Report files changed and corrections made.
9. Identify any findings that remain unresolved.
10. Recommend running `/code-review-feature $ARGUMENTS` again against the updated diff.

Do not claim that a finding is fixed until the relevant change has been verified.

---

## Strict Rules

- Never edit files before explicit user approval.
- Never start one reviewer before the other.
- Never skip the pre-flight checks.
- Never proceed without a valid specification file.
- Never treat untracked files as reviewed when their contents were not supplied to the reviewers.
- Never present one reviewer's output as a complete two-reviewer result.
- Never invent findings or line numbers.
- Never report unrelated legacy issues as defects in the current feature.
- Never weaken or remove existing tests to make the review pass.
- Never silently ignore a critical or high-severity finding.
- Never claim a security audit guarantees the application is secure.
- Never implement suggestions that were not approved.
- Never commit or push changes as part of this workflow unless separately requested and explicitly authorized.

**Final principle:** Security and quality must be independently reviewed, findings must be evidence-based, and no implementation changes may happen without the user's explicit approval.