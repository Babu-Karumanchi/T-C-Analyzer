---
description: Seed realistic dummy Terms & Conditions documents and analysis data for a specific user
argument-hint: "&lt;user_id&gt; &lt;count&gt; &lt;months&gt;"
allowed-tools: Read, Glob, Grep, Bash(python:*), Bash(git:*)
---

Read the project documentation and inspect the existing application architecture before generating any data.

Your task is to seed realistic dummy Terms & Conditions documents and associated analysis records for a specific existing user in the T&C Analyzer application.

Do not assume database tables, ORM models, database filenames, storage paths, analysis statuses, or AI-provider integrations. Discover them from the codebase.

User input: $ARGUMENTS

## Step 1: Parse arguments

Extract from `$ARGUMENTS`:

- `user_id`: integer identifying the existing user
- `count`: integer representing the number of documents to create
- `months`: integer representing the number of past months across which document creation dates should be distributed

Validate that:

- Exactly three arguments are provided.
- All arguments are valid integers.
- `user_id` is positive.
- `count` is positive.
- `months` is positive.

If validation fails, stop and display:

Usage: `/seed-tc-data <user_id> <count> <months>`

Example: `/seed-tc-data 1 20 6`

Do not continue with invalid arguments.

## Step 2: Inspect the project

Before generating data, inspect:

1. `CLAUDE.md` and relevant project documentation.
2. Database initialization and connection code.
3. User, document, analysis, and related database models.
4. Existing document upload and storage mechanisms.
5. Existing analysis and risk-classification logic.
6. Existing enums, constraints, relationships, and required fields.
7. Existing seed scripts, fixtures, or factories.

Determine:

- How users are represented and identified.
- How documents are stored and associated with users.
- How document content and extracted text are persisted.
- How analysis results and findings are represented.
- Which fields are mandatory.
- Which statuses and risk levels are valid.
- How database transactions are managed.

Use the existing project conventions.

Do not create a parallel schema or introduce a new database connection pattern.

## Step 3: Verify the user

Using the application's existing database access pattern, confirm that `user_id` exists.

If the user does not exist, stop and display:

`No user found with id <user_id>.`

Do not create the user automatically.

Do not modify existing user records.

## Step 4: Generate realistic dummy data

Create a temporary Python seeding script that generates the requested number of realistic Terms & Conditions documents.

Use varied fictional organizations and services, such as:

- E-commerce platforms
- Subscription services
- Social media platforms
- Financial technology services
- Food delivery services
- Travel booking platforms
- Cloud storage providers
- Digital entertainment platforms
- Online education services
- Mobile applications

Generate varied document titles and realistic Terms & Conditions content.

Each document should contain plausible clauses covering relevant topics, such as:

- Automatic subscription renewal
- Cancellation and refund policies
- Personal data collection and sharing
- Third-party advertising and tracking
- Arbitration and dispute resolution
- Limitation of liability
- Unilateral changes to terms
- Account suspension and termination
- Data retention and deletion
- Intellectual property rights
- Geographic restrictions
- Payment obligations and additional fees

Vary the content, wording, document length, and clause combinations.

Avoid copying actual companies' Terms & Conditions or generating documents that appear to be genuine legal agreements from real organizations. Use fictional company names and clearly mark generated documents as test data wherever the schema supports it.

### Date distribution

Distribute document creation dates randomly across the past `months` months.

Ensure dates are valid and do not exceed the current date.

Use the application's existing timestamp conventions and timezone handling.

### Analysis data

If the project supports persisted analysis records, generate realistic analysis data that conforms to the existing schema.

Where supported, include:

- Overall risk assessment
- Risk levels using existing project-defined values
- Individual findings
- Finding titles and explanations
- Exact supporting quotations from the generated document
- Recommendations or suggested actions
- Relevant document sections
- Analysis status and timestamps

Every supporting quotation must exist verbatim in its associated generated document.

Do not invent risk levels, database fields, or analysis statuses.

If analysis is normally performed through an external AI provider, do not make paid API calls. Use existing test fixtures, factories, or documented mock mechanisms where available.

Never fabricate completed AI analysis records that violate the application's expected data structure.

If analysis data cannot safely be generated using existing project conventions, seed only the document data and clearly report what was omitted.

## Step 5: Database safety and insertion

Use the database connection pattern discovered in the project.

Requirements:

1. Do not hardcode the database filename or connection string.
2. Use parameterized queries or the project's ORM.
3. Associate every generated record with the specified user.
4. Respect foreign keys, unique constraints, and existing validation rules.
5. Use a single transaction for all database inserts.
6. Roll back all inserted records if any insertion fails.
7. Do not delete, overwrite, or modify existing user data.
8. Do not disable database constraints.
9. Do not modify application source code or database schemas.
10. Do not commit the temporary seeding script or generated test artifacts unless explicitly requested.

If documents require physical files, follow the existing storage mechanism. Ensure database rollback does not leave orphaned files. Clean up any files created by a failed run.

Before executing the script, review it for correctness and confirm that it targets only the requested user's dummy data.

## Step 6: Execute and verify

Run the seeding script.

After successful insertion:

- Verify the number of documents created.
- Verify that all records belong to the requested user.
- Verify that document relationships are valid.
- Verify that generated timestamps fall within the requested date range.
- Verify that supporting quotations match their source documents.
- Verify that no pre-existing records were modified.
- Verify that the transaction completed successfully.

If any verification fails, report the problem and do not claim success.

## Step 7: Report results

Print a concise summary containing:

- User ID
- Number of documents requested
- Number of documents successfully inserted
- Number of analysis records inserted, if applicable
- Date range covered
- Document categories or service types generated
- A sample of 5 inserted documents, including their IDs, titles, creation dates, and analysis status where available

If fewer than 5 documents were created, display all inserted documents.

Also report:

- Whether analysis data was generated
- Whether any generated files were created
- Any limitations or skipped records
- Whether the transaction committed successfully

Do not expose sensitive user information.

## Important rules

- Never seed data for a nonexistent user.
- Never modify existing user data.
- Never call paid AI APIs.
- Never invent database structures or application behavior.
- Never bypass project validation or database constraints.
- Never claim records were inserted without verifying them.
- Keep all generated data clearly identifiable as test data.
- Remove temporary scripts and artifacts when they are no longer needed.
- Follow the project's existing coding and database conventions.