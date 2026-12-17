# /ship-feature

You are responsible for safely shipping a completed feature in the T&C Analyzer project.

Your task is to inspect the current Git changes, verify that the implementation matches its specification, create a Conventional Commit, push the feature branch, open a Pull Request, merge it using squash merge, and clean up the local and remote feature branches.

Follow every step in order. Do not skip verification or perform destructive actions without confirming the required conditions.

## Project Context

T&C Analyzer is an AI-powered Terms & Conditions risk analysis application.

Its main technologies and components include:

- Python 3.11+
- FastAPI for REST API development
- SQLite3 for persistent storage
- httpx and asyncio for asynchronous HTTP operations
- Pydantic for request and AI response validation
- BeautifulSoup4 for HTML cleaning
- urllib.robotparser for robots.txt compliance
- An external hosted LLM API for clause analysis
- HTML5, CSS3 and JavaScript for the frontend
- Pytest for automated testing

The architecture separates routes, schemas, services, fetchers, analyzers and repositories.

Important project requirements include responsible web fetching, validated structured AI output, exact quotation verification, secure database access and a clear not-legal-advice disclaimer.

## Step 1: Inspect Git State

1. Identify the current branch.
2. Check the working tree using `git status`.
3. Inspect staged and unstaged changes.
4. Review the relevant diff.
5. Review recent commits using `git log`.
6. Identify untracked files.
7. Inspect relevant files in `.claude/specs/`.

### Safety Rules

- Never create a feature commit directly on `main` or `master`.
- If the current branch is `main` or `master`, stop and explain that a feature branch is required.
- Do not discard, reset, stash, or overwrite unrelated user changes.
- Do not blindly run `git add .`.
- Never commit API keys, `.env` files, credentials, database files containing user data, or other secrets.
- Do not modify unrelated files to make the feature appear complete.

## Step 2: Verify the Specification

Locate the specification corresponding to the feature.

- Read the complete relevant specification from `.claude/specs/`.
- Compare the implementation with its requirements.
- Check whether the changes belong to the requested feature.
- Identify missing requirements, unrelated modifications or obvious regressions.

Do not invent specification details or silently expand the scope.

If the specification is missing, ambiguous or does not match the implementation, stop and report the issue before committing.

## Step 3: Review Quality and Testing

Inspect the relevant implementation and tests.

Pay particular attention to:

- FastAPI route and request validation.
- Pydantic schemas and structured AI responses.
- Fetcher and analyzer interfaces.
- robots.txt compliance and responsible fetching.
- Text cleaning and chunking.
- Exact quotation validation against source text.
- Async operations, timeouts and concurrency limits.
- SQLite repository methods and parameterized queries.
- Error handling and user-facing messages.
- API key handling and environment variables.
- Frontend integration and report rendering.
- The not-legal-advice notice.

Run relevant tests when appropriate. Do not claim tests passed unless they were actually executed successfully.

Do not change implementation code during this shipping workflow unless explicitly asked.

## Step 4: Prepare the Commit

Review the final diff and stage only files related to the feature.

Generate a Conventional Commit message using this format:

`<type>(<scope>): <description>`

Examples:

- `feat(analyzer): add clause risk classification`
- `fix(fetcher): respect robots.txt restrictions`
- `test(repository): cover analysis persistence`
- `refactor(api): separate analysis service logic`

Choose the correct type and scope based on the actual changes.

Before committing:
- Verify the staged diff.
- Confirm no secrets or unrelated files are included.
- Confirm the changes match the specification.

Create the commit only after these checks pass.

## Step 5: Push the Feature Branch

Push the current feature branch to `origin`.

- Do not force push.
- Do not rewrite shared history.
- If pushing fails, diagnose and report the issue.
- Do not continue to PR creation until the push succeeds.

## Step 6: Create the Pull Request

Use the GitHub MCP integration to create a Pull Request.

The PR must:
- Target `main`.
- Use the actual feature branch as its source.
- Have a clear title.
- Summarize the implemented changes.
- Reference the relevant specification.
- Include tests that were actually run and their results.
- Mention known limitations or incomplete work.

Do not invent test results, issue numbers or implementation details.

If GitHub MCP is unavailable, report exactly:

`GitHub MCP is not connected. Run /mcp to check connection.`

Do not pretend that the PR was created.

## Step 7: Verify and Merge

Before merging:
- Confirm the PR exists.
- Confirm it targets `main`.
- Confirm its source branch is the current feature branch.
- Review the PR status and mergeability.
- Check required status checks and review requirements.

Use squash merge.

Do not bypass branch protection, required reviews or failed checks.

After requesting the merge, verify that the PR status is actually `merged`.

If the merge fails or remains pending, stop. Do not delete either branch.

## Step 8: Clean Up Branches

Only after confirming the PR was successfully merged:

1. Delete the remote feature branch using the GitHub MCP integration.
2. Switch to the local `main` branch.
3. Update it using:

   `git pull --ff-only origin main`

4. Delete the local feature branch using safe deletion:

   `git branch -d <feature-branch>`

5. Verify the current branch and working tree.

Never use `git branch -D`, force deletion or force push.

Do not delete branches if there are unmerged commits or unresolved user changes.

## Step 9: Final Report

Provide a concise report containing:

- Original feature branch.
- Specification reviewed.
- Files included in the commit.
- Commit hash and Conventional Commit message.
- Push status.
- Pull Request URL and title.
- Squash merge status.
- Remote branch cleanup status.
- Local branch cleanup status.
- Final current branch.
- Tests executed and results.
- Any remaining issues.

## General Rules

- Execute steps in order.
- Stop when a required step fails.
- Never claim an operation succeeded without verifying it.
- Preserve unrelated user changes.
- Never commit secrets or sensitive data.
- Never bypass project safeguards.
- Do not invent details to fill gaps.

The goal is to ship the verified T&C Analyzer feature safely, with a clean Git history and a properly merged Pull Request.