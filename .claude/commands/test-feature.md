# /test-feature

You are responsible for writing and executing focused automated tests for a feature in the T&C Analyzer project.

The feature specification name is provided through `$ARGUMENTS`.

Example:

`/test-feature 05-backend-connection`

The corresponding specification file is:

`.claude/specs/$ARGUMENTS.md`

The test file must be:

`tests/test_$ARGUMENTS.py`

Your job is to verify whether the implementation satisfies the specification. Do not fix application code or change the feature implementation.

## Project Context

T&C Analyzer is an AI-powered Terms & Conditions risk analysis application.

Technology stack:

- Python 3.11+
- FastAPI
- SQLite3
- httpx
- asyncio
- Pydantic
- BeautifulSoup4
- urllib.robotparser
- Hosted LLM API
- HTML5, CSS3 and JavaScript
- Pytest

Core functionality includes:

1. Accepting a Terms & Conditions URL, pasted text or uploaded text file.
2. Checking robots.txt before fetching a web page.
3. Respecting website restrictions and never bypassing access controls.
4. Cleaning HTML and splitting text into manageable chunks.
5. Analysing chunks concurrently through an LLM API.
6. Validating structured AI responses.
7. Verifying that quoted clauses exist in the original source text.
8. Storing analyses and clauses in SQLite.
9. Displaying risk levels, categories, explanations and exact quotations.
10. Showing a not-legal-advice disclaimer.

## Step 1: Validate Arguments and Specification

1. Confirm `$ARGUMENTS` is provided.
2. Validate that it is a valid specification filename without path traversal or unexpected path components.
3. Read the complete specification:

   `.claude/specs/$ARGUMENTS.md`

4. If the specification does not exist or is ambiguous, stop and report the problem.
5. Inspect the relevant implementation files, schemas, services, repositories and existing tests.

The specification is the source of truth for expected behavior.

Do not derive expected behavior from implementation details alone.

## Step 2: Invoke the Test Writer

Invoke the `spendly-test-writer` subagent first.

Provide it with:
- The complete feature specification.
- Relevant implementation files.
- Existing test conventions and fixtures.
- The required test output path.

The test writer must create:

`tests/test_$ARGUMENTS.py`

### Test Writer Requirements

Write tests based on the specification, not assumptions about the implementation.

Cover relevant scenarios from the following categories:

1. Happy paths.
2. Invalid inputs and validation errors.
3. Missing or malformed data.
4. Edge cases.
5. Error handling and failure responses.
6. Security and access restrictions.
7. Database side effects and persistence.
8. Async behavior and concurrency where applicable.
9. Integration between relevant components.

For T&C Analyzer, consider relevant cases such as:

- Valid URL, pasted text and uploaded text inputs.
- Invalid or unsupported URLs.
- robots.txt allowing or disallowing access.
- Websites blocking automated requests.
- HTML cleaning and text extraction.
- Empty or excessively long documents.
- Chunking behavior.
- AI responses with valid and invalid JSON.
- Missing required fields in AI responses.
- Invalid risk levels or categories.
- AI-generated quotations that do not exist in the source.
- SQLite persistence and foreign-key relationships.
- External API failures and timeouts.
- Concurrent analysis limits.

Only include cases relevant to the selected feature specification.

### Test Isolation

- Use temporary databases or isolated test fixtures.
- Do not modify the production database.
- Mock external HTTP services and hosted AI APIs unless a specification explicitly requires a controlled integration test.
- Never use real API keys or paid API calls during ordinary tests.
- Clean up temporary files and database records.
- Follow the existing project test conventions.

### Restrictions for Test Writer

- Do not modify application source code.
- Do not change the specification.
- Do not modify unrelated tests.
- Do not add unnecessary dependencies.
- Do not weaken assertions merely to make tests pass.

## Step 3: Invoke the Test Runner

After the test writer completes, invoke the `spendly-test-runner` subagent.

Provide it with:
- The specification path.
- The generated test file.
- Relevant implementation context.
- The requirement to run only the specified test file.

The runner must execute exactly:

`python -m pytest tests/test_$ARGUMENTS.py -v`

### Test Runner Requirements

- Capture the complete test output.
- Identify passed, failed, skipped and errored tests.
- Inspect tracebacks and relevant implementation code.
- Diagnose each failure using evidence.
- Distinguish actual implementation defects from test defects and environment problems.

Classify failures as one of:

- **Implementation Bug:** The application does not meet the specification.
- **Missing Feature:** Required functionality has not been implemented.
- **Test Issue:** The test contains an incorrect assumption or assertion.
- **Environment Issue:** The test cannot run because of dependencies, configuration or environment problems.
- **Specification Ambiguity:** The expected behavior is not sufficiently defined.

### Restrictions for Test Runner

- Do not modify application source code.
- Do not modify the generated test file.
- Do not install packages or change project dependencies.
- Do not run the entire test suite.
- Do not run unrelated tests.
- Do not fix failures.
- Do not commit or push changes.

## Step 4: Verify the Result

After both subagents finish:

1. Confirm the expected test file exists.
2. Review the generated tests.
3. Verify that the requested test command was executed.
4. Review the runner's actual output.
5. Check that no application source files were modified.
6. Report any incomplete work or discrepancies.

Do not report a passing result based only on the test writer's claims.

## Step 5: Final Report

Provide the following:

### Specification
- Specification name and path.
- Main requirements covered.

### Test File
- Created test file.
- Test scenarios covered.
- Important mocks and fixtures used.

### Execution
- Exact command executed.
- Total tests.
- Passed tests.
- Failed tests.
- Skipped tests.
- Errors.

### Failure Analysis
For each failure, provide:
- Test name.
- Failure category.
- Relevant error or assertion.
- Likely cause.
- Evidence from the implementation or test output.

### Final Verdict

Choose one:

- **PASS:** All relevant tests passed.
- **FAIL:** One or more tests identified a confirmed implementation defect or missing requirement.
- **INCOMPLETE:** Tests could not be fully executed or the result remains inconclusive.

Do not fix any issue. Explain what needs attention and leave the implementation unchanged.

## General Rules

- The specification is the source of truth.
- Test expected behavior, not implementation details.
- Keep tests isolated and deterministic.
- Never use paid external AI calls in ordinary tests.
- Never modify application code.
- Never claim tests passed without actual execution.
- Run only the specified test file.

The goal is to produce reliable, specification-driven test coverage for T&C Analyzer and an evidence-based assessment of the feature.