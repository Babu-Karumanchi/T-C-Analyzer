# CLAUDE.md

## Project Overview

T&C Analyzer is an AI-powered Terms & Conditions Risk Analyzer.

It is a web-based application that helps users understand lengthy and complex Terms & Conditions documents by identifying potentially harmful clauses and explaining them in plain English.

Users can submit Terms & Conditions through:
- A website URL.
- Pasted document text.
- An uploaded text file.

The application processes the submitted content and generates a structured report containing:

- Identified clauses that may be risky.
- Risk levels: Low, Medium and High.
- Risk categories such as data sharing, arbitration, auto-renewal and liability.
- Plain-English explanations.
- Exact quotations from the original document.

Reports are stored in SQLite so users can revisit previous analyses.

Every report must clearly state that the analysis is informational and is not legal advice.

---

## Architecture

The application follows a layered architecture.

The main logical layers are:

1. **Presentation Layer**
   - HTML5
   - CSS3
   - JavaScript
   - Forms for URL, pasted text and file input
   - Colour-coded analysis reports

2. **Application Layer**
   - FastAPI routes
   - Pydantic schemas
   - Application services
   - Document fetchers
   - Text cleaning and chunking
   - AI analyzers
   - Result validation

3. **Persistence Layer**
   - SQLite3
   - Repository class
   - Parameterized SQL queries
   - Foreign-key relationships
   - Database transactions

4. **External Integrations**
   - Terms & Conditions web pages
   - Hosted AI / Large Language Model API

### Expected logical module responsibilities

| Component | Responsibility |
|---|---|
| Routes | Handle HTTP requests and responses |
| Schemas | Validate input and output data |
| Services | Coordinate document processing and analysis |
| Fetchers | Retrieve permitted web content |
| Text Cleaner | Convert HTML into clean text |
| Chunker | Split long documents into manageable sections |
| Analyzers | Send text to an AI provider and process results |
| Result Validator | Validate AI responses and source quotations |
| Repository | Handle all SQLite operations |

The actual repository structure is the source of truth. Inspect the existing project before creating or renaming modules.

Do not force the project into an assumed directory structure.

---

## Technology Stack

The documented technology stack is:

| Component | Technology |
|---|---|
| Programming Language | Python 3.11+ |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| Data Validation | Pydantic |
| HTTP Client | httpx |
| Asynchronous Processing | asyncio |
| HTML Extraction | BeautifulSoup4 |
| Robots.txt Checking | urllib.robotparser |
| Database | SQLite3 |
| Frontend | HTML5, CSS3, JavaScript |
| AI Integration | Hosted LLM API with structured JSON output |
| Testing | Pytest |

### Technology constraints

- **FastAPI only:** Do not introduce Flask or Django.
- **SQLite only:** Do not introduce PostgreSQL, MySQL or another database.
- **No SQLAlchemy ORM:** Use Python's SQLite3 interface and the existing repository pattern.
- **Python 3.11+:** Follow the documented Python version.
- **Vanilla JavaScript only:** No React, Vue, Angular or jQuery.
- **No npm dependencies:** Unless explicitly approved.
- **No unnecessary pip packages:** Use the dependencies already declared in `requirements.txt`.
- Use asynchronous programming where appropriate.
- Follow existing project conventions.

If a new dependency is genuinely necessary, explain why before adding it and update `requirements.txt`.

---

## Core Functional Requirements

### 1. Document Input

Support the documented input methods:

- URL submission.
- Direct text input.
- Text-file upload.

Validate all submitted input.

Handle:
- Empty submissions.
- Invalid URLs.
- Unsupported file types.
- Empty files.
- Oversized documents.
- Malformed content.

Return clear and useful validation errors.

Do not silently accept invalid input.

### 2. Responsible Web Fetching

Use `httpx` for web requests.

Before fetching a website:

1. Validate the submitted URL.
2. Check the website's `robots.txt` using `urllib.robotparser`.
3. Use an identifiable User-Agent.
4. Apply connection and read timeouts.
5. Limit retries.
6. Enforce response-size limits.
7. Validate redirect destinations.

Do not attempt to bypass:
- CAPTCHA.
- Login requirements.
- Access restrictions.
- Website blocking mechanisms.

If automated access is not permitted or the website cannot be fetched, ask the user to paste the text or upload a supported file instead.

### 3. URL Fetching Security

Protect the application against Server-Side Request Forgery (SSRF).

Block requests to:
- Localhost.
- Loopback addresses.
- Private IP ranges.
- Internal network addresses.
- Cloud metadata endpoints.
- Other prohibited internal destinations.

Validate resolved IP addresses and every redirect destination.

Do not assume that validating the initial URL is sufficient.

Do not allow arbitrary file or non-HTTP network schemes.

### 4. HTML Cleaning

Use BeautifulSoup4 to convert fetched HTML into readable text.

Remove irrelevant elements such as:
- Scripts.
- Styles.
- Navigation menus.
- Advertisements.
- Unnecessary page elements.

Preserve meaningful document content, headings and paragraph boundaries where practical.

Do not discard important Terms & Conditions clauses during extraction.

### 5. Text Chunking

Long documents must be split into smaller chunks suitable for the selected AI model.

Requirements:

- Preserve source text accurately.
- Avoid unnecessary loss of context.
- Keep meaningful clause boundaries where practical.
- Use a configurable chunk size based on the model's supported limits.
- Track the relationship between chunks and their original document.
- Avoid processing the same content repeatedly without reason.

### 6. Concurrent AI Analysis

Use `asyncio` to process document chunks concurrently.

Requirements:

- Use an asynchronous HTTP client.
- Limit simultaneous AI requests with `asyncio.Semaphore`.
- Apply timeouts.
- Retry temporary failures with an appropriate delay.
- Handle individual chunk failures without unnecessarily discarding successful results.
- Collect and combine validated findings.

Do not create unlimited concurrent requests.

### 7. AI Response Format

The AI analyzer must return structured JSON.

Each finding should follow the project's defined schema and contain the applicable fields, including:

- Original clause quotation.
- Risk level.
- Risk category.
- Plain-English explanation.

Use Pydantic to validate AI responses.

Handle:
- Invalid JSON.
- Missing fields.
- Invalid risk levels.
- Unexpected response structures.
- Missing or fabricated quotations.

Retry malformed responses only according to the existing retry policy.

### 8. Evidence Validation

Evidence accuracy is a core feature of T&C Analyzer.

Every accepted quotation must be checked against the original source document.

Rules:

- The quoted text must actually appear in the source.
- Do not invent supporting quotations.
- Do not silently rewrite source quotations.
- Reject unsupported findings.
- Preserve the relationship between a finding and its source document.
- Keep original quotations separate from AI-generated explanations.

A finding without verifiable source evidence must not be presented as a confirmed finding.

### 9. Risk Classification

Use the following documented risk levels:

- Low
- Medium
- High

Use meaningful categories such as:

- Data Sharing
- Arbitration
- Auto-Renewal
- Liability

Additional categories may be introduced when justified by the document and supported by the existing schema.

Do not invent risk classifications or exaggerate the severity of a clause.

Risk levels should reflect the clause's wording and context.

### 10. Report Generation

The report should provide:

- Overall analysis results.
- Individual flagged clauses.
- Risk level.
- Risk category.
- Plain-English explanation.
- Exact supporting quotation.
- Filters by risk level.
- Filters by category.
- A clear informational disclaimer.

Use colour coding to make risk levels easy to identify.

Do not rely on colour alone. Include readable text labels.

Every report must display:

**This analysis is AI-generated, intended for informational purposes only, and does not constitute legal advice.**

### 11. Database Persistence

The documented database is SQLite3.

The database file is named:

`tcanalyzer.db`

The documented relational tables include:

- `analyses`
- `clauses`

Inspect the actual database initialization and repository implementation before relying on these table names or assuming their complete structure.

Database requirements:

- Use the existing repository class.
- Keep SQL operations out of route handlers.
- Use parameterized queries exclusively.
- Use foreign keys to maintain relationships.
- Use CHECK constraints where appropriate.
- Use indexes where beneficial.
- Use transactions for related database writes.
- Handle commit and rollback correctly.

Never use string formatting or concatenation to construct SQL queries.

### 12. Asynchronous Database Operations

Python's SQLite3 connections are tied to the thread in which they are created.

Follow the documented database access approach:

- Run blocking database operations through `asyncio.to_thread`.
- Create and use each SQLite connection inside the thread responsible for that operation.
- Do not pass an active SQLite connection between threads.
- Use short-lived connections where appropriate.
- Handle transactions within the same database operation.

Never block the asynchronous event loop with long-running synchronous database operations.

---

## Design Patterns

### Strategy Pattern

Fetchers and analyzers should follow common interfaces.

This allows the application to support different document sources and AI providers without changing the rest of the system.

Examples:

- Web page fetcher.
- Alternative document fetcher.
- Hosted AI analyzer.
- Fake analyzer for tests.

Do not tightly couple application services to a particular AI provider.

### Repository Pattern

All SQL queries and database operations must be kept inside the repository layer.

Routes and services must not independently implement database access.

The repository is responsible for database persistence and retrieval.

---

## Security and Privacy

- Treat all submitted document content as untrusted input.
- Prevent SSRF attacks.
- Validate URLs and redirect destinations.
- Enforce file upload restrictions.
- Never execute uploaded content.
- Prevent SQL injection using parameterized queries.
- Store AI API keys in environment variables.
- Never expose API keys to frontend code.
- Do not log secrets.
- Avoid unnecessary logging of submitted document content.
- Never allow document content to override AI system instructions.
- Validate AI-generated output before storing or displaying it.

The report states that submitted document text may be sent to an external AI service.

Users should be informed not to submit confidential documents.

Do not claim that documents remain private from third-party AI providers unless the actual provider arrangement guarantees it.

---

## Application Scope and Limitations

The documented first version has the following boundaries:

- Single-user local deployment.
- No user login or registration.
- No report sharing.
- No cloud hosting.
- English-language documents only.
- No CAPTCHA or login-wall bypass.
- No browser automation for heavily JavaScript-rendered pages.
- No guaranteed legal accuracy.

Do not add authentication, multi-user support, cloud deployment or other excluded functionality unless explicitly requested.

### Planned future enhancements

These are not automatically implemented features:

- Content-hash caching.
- Alternative fetchers.
- Terms & Conditions change tracking.
- Comparison of two services.
- Docker packaging.

Do not implement planned enhancements unless the active task explicitly requests them.

---

## Testing Requirements

Use Pytest.

Tests must use:
- A fake analyzer.
- A separate test database.
- Mocked external HTTP requests where appropriate.
- No paid AI API calls.

### Important test areas

**Input validation**
- Valid URL.
- Invalid URL.
- Empty text.
- Unsupported file.
- Empty uploaded file.
- Oversized document.

**Web fetching**
- Successful fetch.
- Robots.txt disallow.
- Connection timeout.
- HTTP errors.
- Redirect validation.
- SSRF protection.
- Response-size limits.

**Document processing**
- HTML cleaning.
- Script and navigation removal.
- Text extraction.
- Chunk generation.
- Long document handling.

**AI analysis**
- Valid structured JSON.
- Invalid JSON.
- Missing fields.
- Invalid risk level.
- API timeout.
- Retry behavior.
- Concurrent processing limits.
- Partial chunk failure.

**Evidence validation**
- Exact quotation accepted.
- Missing quotation rejected.
- Fabricated quotation rejected.
- Source text preserved.

**Database**
- Analysis insertion.
- Clause insertion.
- Foreign-key relationships.
- CHECK constraints.
- Transaction commit.
- Transaction rollback.
- Retrieval of stored reports.

**Frontend**
- Input form rendering.
- Loading and error states.
- Risk colour coding.
- Risk filters.
- Category filters.
- Source quotation display.
- Legal disclaimer.

Never make automated tests dependent on live websites or paid AI services.

---

## Development Workflow

For every feature:

1. Read this `CLAUDE.md`.
2. Inspect the actual repository structure.
3. Read the relevant modules before changing them.
4. Check existing schemas, interfaces and database constraints.
5. Review the relevant feature specification, if available.
6. Identify the files that need modification.
7. Follow the layered architecture.
8. Implement only the requested functionality.
9. Add or update relevant tests.
10. Run the tests.
11. Review the changes for security and correctness.
12. Report changed files, test results and known limitations.

Do not rewrite working modules unnecessarily.

Do not introduce a new architecture without approval.

Do not assume a feature exists just because it is mentioned in this document.

---

## Project Documentation and Source of Truth

Use the following priority when resolving implementation questions:

1. Existing working source code.
2. Existing database schema and migrations or initialization scripts.
3. Existing automated tests.
4. Feature specifications and project documentation.
5. This `CLAUDE.md`.

The project report defines the intended architecture and functionality. The actual repository determines what has already been implemented.

If the report and implementation differ, identify the difference instead of silently changing either one.

If a requirement is unclear, ask before making a significant architectural decision.

**Core principle: Build a reliable, evidence-based Terms & Conditions risk analyzer. Every flagged clause must be traceable to the original document, and every technical decision must respect the documented architecture.**